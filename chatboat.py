import gradio
from groq import Groq
client = Groq(
    api_key="",
)
def initialize_messages():
    return [{"role": "system",
             "content": """You are a helpful patient support assistant.You provide general health, guidance, symptom awareness."""}]
    messages_prmt = initialize_messages()
print(type(messages_prmt))
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply
iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=300),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to law"),
                     title="Patient  ChatBot",
                     description="Chat bot for law assistance",
                     theme="soft",
                     examples=["hi","What are the symptoms of fever", "how to take care after surgery", "when should i consult a doctor"]
                     )
iface.launch(share=True)