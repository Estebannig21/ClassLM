from fastapi import FastAPI

app = FastAPI()


@app.get("/LM/{promt}")
async def read_root(promt):
    from google import genai

    client = genai.Client(api_key="AIzaSyBNK0sPvxyTiDsZ47ItLQ5UwDJIlA5zwd0")

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=promt,
    )

    print(response.text)
    return {"Respuesta": response.text}


