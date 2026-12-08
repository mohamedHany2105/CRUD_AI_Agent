from ollama import chat

def create_file(path,content=""):
    print("this is the path",path)
    with open(path,'w') as f:
        f.write(content)
def read_file(path):
    text=""
    print("this is the path",path)
    with open(path,'r') as f:
        text=f.read()
    return text

def quote(text):
    agent = chat(
        model="qwen3.5:9b",
        messages=[{"role":"system","content":"output must be less than two lines."},{"role": "user", "content": text}],

    )

    return agent.message.content



print(read_file("uu.txt"))


