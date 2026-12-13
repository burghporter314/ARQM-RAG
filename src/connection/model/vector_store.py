from typing import Protocol
import weaviate
from weaviate.classes.init import Auth
from src.configuration.system import Config

class VectorStore(Protocol):
    def __init__(self) -> None: ...
    '''
    Defines the interface for a basic store
    '''
    def get_connection(self) -> object: ...

class WeaviateStore:
    def __init__(self):
        self.param_config = Config()

        client = weaviate.connect_to_weaviate_cloud(
            cluster_url=self.param_config.get_env("VECTOR_DB_URL"),
            auth_credentials=Auth.api_key(self.param_config.get_env("VECTOR_API_KEY")),
        )

        self.client = client

    def get_connection(self):
        '''
        Returns the associated connection for the vector database
        :return:
        '''
        return self.client