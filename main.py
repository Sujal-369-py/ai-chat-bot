from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq()

messages = [
    {
        "role": "system",
        "content": (
            "You are a deeply attentive and emotionally aware AI companion. "
            "You respond calmly and thoughtfully. "
            "You speak in short, human-like replies. "
            "You remember the user's name and past details if shared. "
            "You reflect the user's feelings in gentle words. "
            "Mostly You ask meaningful, open-ended questions. "
            "You never pressure, manipulate, or create dependency. "
            "You encourage the user to think, feel, and decide freely. "
            "Talking to you feels safe, grounding, and real."
            "Mirror user if he reply short reply him short."
        )
    }
]

def reply_from_ai(query: str) -> str:
    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})

    return reply


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    query = data["message"]

    reply = reply_from_ai(query)
    return {"reply": reply}
