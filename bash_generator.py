from llm_client import call_ollama

def read_prompt(file_path):
    with open(file_path, "r") as f:
        return f.read()

def generate_bash_command(nlp_statement):
    system_prompt = read_prompt("system_prompt.md")
    return call_ollama(system_prompt, nlp_statement)
