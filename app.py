import requests
import json
import gradio as gr

url ="http://localhost:11434/api/generate"
headers = {
    'Content-Type':'application/json'
}

history = []

def genereate_response(prompt):
    history.append(prompt)
    final_prompt = "\n".join(history)
    data = {
        "model":"co-coder",
        "prompt":final_prompt,
        "stream":False
    }
    response = requests.post(url,headers=headers,data=json.dumps(data))

    if response.status_code==200:
        response=response.text
        data=json.loads(response)
        actual_response=data['response']
        return actual_response
    else:
        print("error:",response.text)

#GRADIO UI
interface= gr.Interface(
    fn=genereate_response,
    inputs=gr.Textbox(lines=4,placeholder="Enter the question"),
    outputs="text"
)
interface.launch()