import json
import re
import numpy as np

from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DOCUMENT_PATH = BASE_DIR / "documents" / "leave_policy.txt"
DATASET_PATH = BASE_DIR / "rag_dataset.json"
OUTPUT_PATH = BASE_DIR / "rag_results.json"


# Load API key from capstone root
ENV_PATH = BASE_DIR.parent / ".env"

load_dotenv(ENV_PATH, override=True)


# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def load_document():

    with open(DOCUMENT_PATH, "r", encoding="utf-8") as file:
        return file.read()


def create_chunks(document):

    sections = re.split(r"(?=^\s*\d+\.)", document, flags=re.MULTILINE)

    return [
        section.strip()
        for section in sections
        if section.strip()
    ]


def retrieve_context(question, chunks, chunk_embeddings):

    question_embedding = np.array(
        embeddings.embed_query(question)
    )

    similarities = np.dot(
        chunk_embeddings,
        question_embedding
    ) / (
        np.linalg.norm(chunk_embeddings, axis=1)
        * np.linalg.norm(question_embedding)
        + 1e-10
    )

    top_indices = np.argsort(similarities)[-3:][::-1]

    return [chunks[i] for i in top_indices]


def generate_answer(question, contexts):

    context = "\n\n".join(contexts)

    prompt = f"""
You are an HR policy assistant.

Answer the user's question using ONLY the supplied policy context.

Rules:
- Do not invent information.
- If the answer is not present in the context, clearly say
  that the provided policy does not specify the information.
- Give a direct and concise answer.

POLICY CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    return response.content


def main():

    print("\n========== RAG PIPELINE ==========\n")

    document = load_document()

    chunks = create_chunks(document)

    print("Document loaded successfully.")
    print("Total policy chunks:", len(chunks))

    chunk_embeddings = np.array(
        embeddings.embed_documents(chunks)
    )

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []

    for item in dataset:

        question = item["question"]

        print("\nProcessing:", item["id"])
        print("Question:", question)

        contexts = retrieve_context(
            question,
            chunks,
            chunk_embeddings
        )

        answer = generate_answer(question, contexts)

        result = {
            "id": item["id"],
            "question": question,
            "ground_truth": item["ground_truth"],
            "contexts": contexts,
            "answer": answer
        }

        results.append(result)

        print("Generated Answer:", answer)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== PIPELINE COMPLETED ==========")
    print("Total Questions:", len(results))
    print("Results saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    main()