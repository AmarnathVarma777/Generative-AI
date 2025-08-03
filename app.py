import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"

headers = {
    "Content-Type": "application/json"
}

def generate_response(prompt):
    data = {
        'model': 'CodeGPT',
        'prompt': prompt,
        'stream': False  # Important: Disable streaming for simple JSON response
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        data = response.json()
        actual_response = data.get('response', 'No response received.')
        return actual_response
    else:
        return f"Error: {response.status_code} - {response.text}"

interface = gr.Interface(
    fn=generate_response,
    inputs=gr.Textbox(lines=4, placeholder="Enter your prompt here..."),
    outputs=gr.Textbox(lines=4, placeholder="Response will appear here..."),
    title="CodeGPT"
)

interface.launch()
