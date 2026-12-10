
from openai import OpenAI
from dotenv import load_dotenv
import os
from retriever import load_documents
from test_embedding import create_embedding
from similarity import cosine_similarity
load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
documents = load_documents()
document_embeddings = {}
for filename, content in documents.items():
    document_embeddings[filename] = create_embedding(content)
print("=" * 45)
print("     LIBRARY MANAGEMENT AI ASSISTANT")
print("=" * 45)
while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() == "quit":
        print("AI: Thank you! Goodbye.")
        break
    if not user_input:
        continue
    question_embedding = create_embedding(user_input)
    scores = []
    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(
            question_embedding,
            embedding
        )
        scores.append((filename, score))
    scores.sort(
        key=lambda x: x[1],
        reverse=True
    )
    top_documents = scores[:3]
    context = ""
    for filename, score in top_documents:
        context += f"\n{filename}\n"
        context += documents[filename]
        context += "\n"
    
    prompt = f"""
    You are a Library Management AI Assistant.

    STRICT RULES:
    1. Answer ONLY using the information in the provided library documents.
    2. Never use your pretrained knowledge to fill missing information.
    3. Never invent book IDs, authors, descriptions, categories,
        availability, or number of copies.
    4. If a detail is missing, clearly say:
        "This information is not available in library records."
    5. Give clear and detailed answers.
    6. Preserve the actual information from the documents.

    LIBRARY DOCUMENTS:
    {context}

    USER QUESTION:
    {user_input}

    Provide your answer in this format when the question is about a book:

    Book Name:
    Author:
    Category:
    Availability:
    Available Copies:
    Description:

    Only include details supported by the library documents.
    If a description is not provided, do not invent one.

    ANSWER:
    """
    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )
        print(
            "\nAI:",
            response.choices[0].message.content
        )
    except Exception as e:
        print("\nError:", e)
