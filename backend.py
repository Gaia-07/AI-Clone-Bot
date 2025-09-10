from openai import OpenAI
def answer(question):
    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
    )

    answer=input("enter your question")

    completion = client.chat.completions.create(

    extra_body={},
    model="openai/gpt-oss-120b:free",
    messages=[
        {
        "role": "user",
        "content": f"{answer}"
        }
    ]
    )
    return completion.choices[0].message.content