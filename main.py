
from src.startup.upload.vector_store import VectorUpload
from src.startup.data_reader.extractor import TextExtractor
from src.startup.upload.vector_store import WeaviateStore

vector_upload = VectorUpload(WeaviateStore())
vector_upload.upload(TextExtractor())