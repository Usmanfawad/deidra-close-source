from openai import OpenAI

from app.settings import Settings
from app.models import ClientInput

settings = Settings()
client = OpenAI(api_key=settings.OPENAI_API_KEY)

def return_openai_response(client_input: ClientInput):
    response = client.responses.create(
        model="gpt-4o",
        instructions=client_input.instruction,
        input=client_input.input_prompt,
)

    return response.output_text



