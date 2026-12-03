import json
import asyncio
import os
import numpy as np
from pathlib import Path
from dotenv import load_dotenv
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.embeddings import HuggingFaceEmbeddings
from ragas.metrics.collections import (
    Faithfulness, AnswerRelevancy, ContextPrecision, ContextRecall
)


BASE_DIR = Path(__file__).resolve().parent
INPUT_PATH = BASE_DIR / "rag_results.json"
OUTPUT_PATH = BASE_DIR / "ragas_scores.json"

ENV_PATH = BASE_DIR.parent / ".env"
load_dotenv(ENV_PATH, override=True)

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set")

# Groq exposes an OpenAI-compatible API, which RAGAS Instructor supports.
groq_client = AsyncOpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Initialize modern RAGAS evaluator LLM
evaluator_llm = llm_factory(
    "openai/gpt-oss-20b",
    provider="openai",
    client=groq_client
)

# Initialize modern Hugging Face embeddings
evaluator_embeddings = HuggingFaceEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

# Initialize RAGAS metrics
faithfulness = Faithfulness(llm=evaluator_llm)

answer_relevancy = AnswerRelevancy(
    llm=evaluator_llm,
    embeddings=evaluator_embeddings
)

context_precision = ContextPrecision(llm=evaluator_llm)

context_recall = ContextRecall(llm=evaluator_llm)


async def main():

    print("\n========== RAGAS EVALUATION ==========\n")

    with open(INPUT_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []

    for item in dataset:

        print("\nEvaluating:", item["id"])

        sample = {
            "user_input": item["question"],
            "response": item["answer"],
            "retrieved_contexts": item["contexts"],
            "reference": item["ground_truth"]
        }

        scores = {}

        try:
            result = await faithfulness.ascore(
                user_input=item["question"],
                response=item["answer"],
                retrieved_contexts=item["contexts"]
            )
            scores["faithfulness"] = result.value
        except Exception as e:
            print("Faithfulness error:", e)
            scores["faithfulness"] = None

        try:
            result = await answer_relevancy.ascore(
                user_input=item["question"],
                response=item["answer"]
            )
            scores["answer_relevancy"] = result.value
        except Exception as e:
            print("Answer Relevancy error:", e)
            scores["answer_relevancy"] = None

        try:
            result = await context_precision.ascore(
                user_input=item["question"],
                reference=item["ground_truth"],
                retrieved_contexts=item["contexts"]
            )
            scores["context_precision"] = result.value
        except Exception as e:
            print("Context Precision error:", e)
            scores["context_precision"] = None

        try:
            result = await context_recall.ascore(
                user_input=item["question"],
                retrieved_contexts=item["contexts"],
                reference=item["ground_truth"]
            )
            scores["context_recall"] = result.value
        except Exception as e:
            print("Context Recall error:", e)
            scores["context_recall"] = None

        results.append({
            "id": item["id"],
            "question": item["question"],
            "scores": scores
        })

        print(scores)

    metric_names = [
        "faithfulness",
        "answer_relevancy",
        "context_precision",
        "context_recall"
    ]

    averages = {}

    for metric in metric_names:

        valid_scores = [
            item["scores"][metric]
            for item in results
            if item["scores"][metric] is not None
        ]

        averages[metric] = (
            float(np.mean(valid_scores))
            if valid_scores else None
        )

    output = {
        "total_questions": len(dataset),
        "averages": averages,
        "individual_results": results
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\n========== FINAL RAGAS RESULTS ==========")

    for metric, score in averages.items():
        print(f"{metric}: {score}")

    print("\nTotal Questions:", len(dataset))
    print("Results saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    asyncio.run(main())