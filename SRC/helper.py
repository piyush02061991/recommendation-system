IMPORT fitz # PyMuPDF
import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

OPEN_API_KEY=os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"]=OPEN_API_KEY

client=OpenAI(api_key=OPEN_API_KEY)



def extract_text_from_pdf(uploaded_file):
    """Extract text from a PDF file."""
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def ask_openai(prompt, max_tokens=500):
    """Send a prompt to OpenAI and get the response."""
    
    
    response = client.chat.completion.create(
        model="gpt-4o",
        messages=[
            {"role": "user",
        "content": prompt}],
        temperature=0.7,
        max_tokens=max_tokens       
    )
    return response.choices[0].message.content


    

    