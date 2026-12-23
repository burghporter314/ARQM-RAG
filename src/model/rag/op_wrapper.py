from src.model.generic import Prompt
import ollama

class Op_Wrapper:
    def __init__(self, prompts: list(Prompt) = [], model = "GPT-OSS"):
        self.prompts = prompts
        self.model = model

    def get_result(self):
        response = ollama.chat(
            model=self.model,
            messages=[
                obj.get_json() for obj in self.prompts
                # {
                #     "role": "system",
                #     "content": "Answer using only the facts provided. If the facts don't contain the answer, say you don't know."
                # },
                # {
                #     "role": "user",
                #     "content": f"<facts>\n{context}\n</facts>\n\nQuestion: {question}",
                # }
            ]
        )
        return response["message"]["content"]