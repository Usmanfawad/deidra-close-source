import os

from fastapi import FastAPI


from app.models import LlmRouterInput, ClientInput
from app.clients.openai.api import return_openai_response
from app.clients.claude.api import return_anthropic_response


app = FastAPI(
    title="Close source routers"
)


@app.post("/llm")
async def llm_router(body: LlmRouterInput):
    if body.client == "openai":
        response = return_openai_response(ClientInput(
            input_prompt=body.prompt,
            instruction=body.instruction
        ))
    elif body.client == "claude":
        response = return_anthropic_response(ClientInput(
            input_prompt=body.prompt,
            instruction=body.instruction
        ))
    else:
        raise ValueError("Unsupported client specified")
    print(body.model_dump_json())
    return {"response": response}

