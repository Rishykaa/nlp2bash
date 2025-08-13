from bash_generator import generate_bash_command

if __name__ == "__main__":
    nlp_input = input("Enter your request in natural language: ")
    bash_cmd = generate_bash_command(nlp_input)
    print("Generated Bash Command:", bash_cmd)
