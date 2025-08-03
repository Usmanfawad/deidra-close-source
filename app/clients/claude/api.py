import anthropic

from app.settings import Settings
from app.models import ClientInput

settings = Settings()
client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)

def return_anthropic_response(client_input: ClientInput):
    message = client.messages.create(
        model=settings.ANTHROPIC_MODEL,
        max_tokens=1000,
        temperature=1,
        system=client_input.instruction,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": client_input.input_prompt
                    }
                ]
            }
        ]
    )
    return message.content