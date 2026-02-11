
import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate(query, hits):
    ctx = "\n".join([p.payload.get("text","") for p in hits])
    prompt = f"Context:\n{ctx}\n\nQuestion:{query}\nAnswer:"
    return client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}],
        temperature=0
    ).choices[0].message.content
