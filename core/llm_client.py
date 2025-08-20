import google.generativeai as genai
import time

def configure_genai(api_key):
    genai.configure(api_key=api_key)

def cobol_to_python(cobol_code, api_key):
    configure_genai(api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    # Chunking logic
    def get_chunks(code, chunk_size=1000):
        for i in range(0, len(code), chunk_size):
            yield code[i:i + chunk_size]

    chunks = get_chunks(cobol_code)
    python_code = ""
    for chunk in chunks:
        prompt = (
            "Translate the following COBOL code into clean Python 3. "
            "Preserve logic, structure, and semantics. Avoid external libraries.\n\n"
            f"COBOL:\n{chunk}\n\nPython:"
        )
        response = model.generate_content(prompt)
        python_code += response.text
        time.sleep(1)  # Rate limiting

    return python_code
