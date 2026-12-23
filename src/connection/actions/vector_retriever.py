from src.connection.model import VectorStore
from src.configuration.system import Config
from weaviate.classes.query import MetadataQuery
from sentence_transformers import SentenceTransformer
from src.connection.model import WeaviateStore
import ollama

class VectorRetriever:
    def __init__(self, vector_store: VectorStore = WeaviateStore()):
        self.vector_store = vector_store
        self.param_config = Config()

    def retrieve(self):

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

        finally:
            store.close()
        for text, dist in retrieve(QUESTION):
            print(f"{dist:.3f} {text}")