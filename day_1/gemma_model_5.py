from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

response = client.chat.completions.create(
    model="gemma-3-1b",
    messages=[
        {
            "role": "user",
            "content": "Explain NLP in simple words?"
        }
    ]
)

answer=response.choices[0].message.content

with open("output5.txt","w",encoding="utf-8") as file:
    file.write(answer)

print("Responce saved to the text fiile:")   