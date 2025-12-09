import subprocess
import json

def run_local_llm(prompt, model="llama3.2"):
    # Using subprocess to call ollama CLI
    cmd = ["ollama", "run", model, prompt]
    try:
        # Prevent hanging by adding timeout if needed, but for now standard run
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if result.returncode != 0:
            return f"Error calling Ollama: {result.stderr}"
        return result.stdout.strip()
    except FileNotFoundError:
        return "Error: Ollama executable not found. Please install Ollama."
    except Exception as e:
        return f"Exception calling Ollama: {str(e)}"
