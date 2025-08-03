from pydantic import BaseModel
from typing import Literal


class LlmRouterInput(BaseModel):
    client: Literal["claude","openai"]
    prompt: str
    instruction: str

class ClientInput(BaseModel):
    instruction: str
    input_prompt: str

