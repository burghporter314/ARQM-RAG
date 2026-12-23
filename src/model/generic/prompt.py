from typing import Protocol

class Prompt(Protocol):
    def __init__(self, prefixes=[],
                 postfixes=[],
                 message:str = "",
                 role="") -> None: ...
    '''
    Defines the interface for a constructed prompt
    '''

    def get_json(self) -> object:...

class RAGPrompt:
    def __init(self, prefixes=[],
                 postfixes=[],
                 message:str = "",
                 role="user"):
        self.prefixes = prefixes
        self.postfixes = postfixes
        self.message = message
        self.role = role

        self.content = self.__construct_content__()


    def __construct_content__(self):

        formulated = "\n".join(text for text in self.prefixes)
        formulated += self.message + "\n"
        formulated += "\n".join(text for text in self.postfixes)
        return formulated


    def get_json(self):
        return {
            "role": self.role,
            "content": self.content
        }