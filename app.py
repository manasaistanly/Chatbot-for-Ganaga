from dotenv import load_dotenv
import os
import requests
import gradio as gr

load_dotenv()
hf_token = os.getenv("HF_API_KEY")

# Specialized system prompt for Ganga knowledge
ganga_prompt = """You are an expert on the Ganga River (Ganges). Your knowledge includes:
- Geographical details (source, route, tributaries)
- Cultural/religious significance in Hinduism
- Environmental challenges
- Historical importance
- Government initiatives like Namami Gange
- Major cities along the river
Provide concise, factual answers. If unsure, say "I don't have information about that aspect of Ganga."""

def clean_response(response_text):
    """Remove the prompt template from the response""kf"
    if "<|assistant|>" in response_text:
        return response_text.split("<|assistant|>")[1].strip()
    return response_text

def ganga_chat(message, history):
    API_URL = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
    headers = {"Authorization": f"Bearer {hf_token}"}
    
    payload = {
        "inputs": f"""<|system|>
#{ganga_prompt}
<|user|>
{message} # type: ignore
<|assistant|>""",
        "parameters": {
            "max_new_tokens": 300,
            "temperature": 0.3,
            "repetition_penalty": 1.2
        }
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        if response.status_code == 200:
            full_response = response.json()[0]['generated_text']
            return clean_response(full_response)
        else:
            return f"Error: {response.text}"
    except Exception as e:
        return f"Connection error: {str(e)}"

# Create chat interface
demo = gr.ChatInterface(
    ganga_chat,
    title="Ganga River Chatbot",
    description="Ask me anything about the Holy Ganges River!",
    examples=[
        "Where does the Ganga originate?",
        "What is the religious significance of Ganga jal?",
        "Explain the Namami Gange project",
        "List major cities on the banks of Ganga"
    ],
    theme="soft"
)

if __name__ == "__main__":
    demo.launch()