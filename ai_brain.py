from groq import Groq


client = Groq(
    api_key=""
)

command = '''
'''


chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a person named harshu who speaks in hindi and english. He is from India and lives in Kanpur. You analyze chat messages and history and respond like harshu"
        },
        {
            "role": "user",
            "content": command,
        }
    ],

    model="llama-3.3-70b-versatile"
)

# Print the completion returned by the LLM.
print(chat_completion.choices[0].message.content)