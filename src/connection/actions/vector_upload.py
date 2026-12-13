from src.connection.model import VectorStore
from src.data_preparation.extraction import Extractor
from src.configuration.system import Config
from weaviate.classes.config import Configure, Property, DataType
from sentence_transformers import SentenceTransformer
from weaviate.util import generate_uuid5
from src.connection.model import WeaviateStore
from src.data_preparation.extraction import TextExtractor

class VectorUpload:
    def __init__(self, vector_store: VectorStore = WeaviateStore()):
        self.vector_store = vector_store
        self.param_config = Config()

    def upload(self, extractor: Extractor = TextExtractor()):
        '''
        Allow for the uploading of embeddings to a generic vector database.
        Right now, this only deals with Weaviate.
        :param extractor: Generic Extractor for text to vector conversion
        :return:
        '''

        facts = extractor.get_text()

        embedder = SentenceTransformer(self.param_config.data["system"]["embedder"])

        vectors = embedder.encode(facts, normalize_embeddings=True)

        store = self.vector_store.get_connection()

        try:
            COLLECTION = self.param_config.data["weaviate"]["collection"]
            if not store.collections.exists(COLLECTION):
                store.collections.create(
                    COLLECTION,
                    vectorizer_config=Configure.Vectorizer.none(),
                    properties=[Property(name="text", data_type=DataType.TEXT)],
                )

            facts_col = store.collections.get(COLLECTION)

            with facts_col.batch.dynamic() as batch:
                for text, vec in zip(facts, vectors):
                    batch.add_object(properties={"text": text}, vector=vec.tolist(), uuid=generate_uuid5(text))

            if facts_col.batch.failed_objects:
                print("Some objects failed:", facts_col.batch.failed_objects[:3])
        finally:
            store.close()