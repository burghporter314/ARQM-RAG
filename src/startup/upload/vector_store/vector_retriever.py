from .vector_store import VectorStore
from src.startup.data_reader.extractor import Extractor
from src.startup.configuration import Config
from weaviate.classes.query import MetadataQuery
from sentence_transformers import SentenceTransformer
import ollama

class VectorRetriever:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
        self.param_config = Config()

    def retrieve(self, extractor: Extractor):

        COLLECTION = self.param_config.data["weaviate"]["collection"]
        LLM_MODEL = self.param_config.data["system"]["model"]
        QUESTION = "What is my education history?"

        embedder = SentenceTransformer(self.param_config.data["system"]["embedder"])

        store = self.vector_store.get_connection()

        try:
            facts_col = store.collections.get(COLLECTION)

            def retrieve(question, k=5):
                qvec = embedder.encode(question, normalize_embeddings=True).tolist()
                res = facts_col.query.near_vector(
                    near_vector=qvec,
                    limit=k,
                    return_metadata=MetadataQuery(distance=True),
                )
                return [(o.properties["text"], o.metadata.distance) for o in res.objects]

            def ask(question):
                hits = retrieve(question)
                context = "\n".join(f"- {text}" for text, _ in hits)
                response = ollama.chat(
                    model=LLM_MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": "Answer using only the facts provided. If the facts don't contain the answer, say you don't know."
                        },
                        {
                            "role": "user",
                            "content": f"<facts>\n{context}\n</facts>\n\nQuestion: {question}",
                        }
                    ]
                )
                return response["message"]["content"]

            for text, dist in retrieve(QUESTION):
                print(f"{dist:.3f} {text}")

            print(ask(QUESTION))
        finally:
            store.close()