# import json
# import asyncio
# import os
# import numpy as np
# from pathlib import Path
# from dotenv import load_dotenv
# from openai import AsyncOpenAI
# from ragas.llms import llm_factory
# from ragas.embeddings import HuggingFaceEmbeddings
# from ragas.metrics.collections import (
#     Faithfulness, AnswerRelevancy, ContextPrecision, ContextRecall
# )


# BASE_DIR = Path(__file__).resolve().parent
# INPUT_PATH = BASE_DIR / "rag_results.json"
# OUTPUT_PATH = BASE_DIR / "ragas_scores.json"

# ENV_PATH = BASE_DIR.parent / ".env"
# load_dotenv(ENV_PATH, override=True)

# groq_api_key = os.getenv("GROQ_API_KEY")
# if not groq_api_key:
#     raise RuntimeError("GROQ_API_KEY is not set")

# # Groq exposes an OpenAI-compatible API, which RAGAS Instructor supports.
# groq_client = AsyncOpenAI(
#     api_key=groq_api_key,
#     base_url="https://api.groq.com/openai/v1"
# )

# # Initialize modern RAGAS evaluator LLM
# evaluator_llm = llm_factory(
#     "openai/gpt-oss-20b",
#     provider="openai",
#     client=groq_client
# )

# # Initialize modern Hugging Face embeddings
# evaluator_embeddings = HuggingFaceEmbeddings(
#     model="sentence-transformers/all-MiniLM-L6-v2"
# )

# # Initialize RAGAS metrics
# faithfulness = Faithfulness(llm=evaluator_llm)

# answer_relevancy = AnswerRelevancy(
#     llm=evaluator_llm,
#     embeddings=evaluator_embeddings
# )

# context_precision = ContextPrecision(llm=evaluator_llm)

# context_recall = ContextRecall(llm=evaluator_llm)


# async def main():

#     print("\n========== RAGAS EVALUATION ==========\n")

#     with open(INPUT_PATH, "r", encoding="utf-8") as file:
#         dataset = json.load(file)

#     results = []

#     for item in dataset:

#         print("\nEvaluating:", item["id"])

#         sample = {
#             "user_input": item["question"],
#             "response": item["answer"],
#             "retrieved_contexts": item["contexts"],
#             "reference": item["ground_truth"]
#         }

#         scores = {}

#         try:
#             result = await faithfulness.ascore(
#                 user_input=item["question"],
#                 response=item["answer"],
#                 retrieved_contexts=item["contexts"]
#             )
#             scores["faithfulness"] = result.value
#         except Exception as e:
#             print("Faithfulness error:", e)
#             scores["faithfulness"] = None

#         try:
#             result = await answer_relevancy.ascore(
#                 user_input=item["question"],
#                 response=item["answer"]
#             )
#             scores["answer_relevancy"] = result.value
#         except Exception as e:
#             print("Answer Relevancy error:", e)
#             scores["answer_relevancy"] = None

#         try:
#             result = await context_precision.ascore(
#                 user_input=item["question"],
#                 reference=item["ground_truth"],
#                 retrieved_contexts=item["contexts"]
#             )
#             scores["context_precision"] = result.value
#         except Exception as e:
#             print("Context Precision error:", e)
#             scores["context_precision"] = None

#         try:
#             result = await context_recall.ascore(
#                 user_input=item["question"],
#                 retrieved_contexts=item["contexts"],
#                 reference=item["ground_truth"]
#             )
#             scores["context_recall"] = result.value
#         except Exception as e:
#             print("Context Recall error:", e)
#             scores["context_recall"] = None

#         results.append({
#             "id": item["id"],
#             "question": item["question"],
#             "scores": scores
#         })

#         print(scores)

#     metric_names = [
#         "faithfulness",
#         "answer_relevancy",
#         "context_precision",
#         "context_recall"
#     ]

#     averages = {}

#     for metric in metric_names:

#         valid_scores = [
#             item["scores"][metric]
#             for item in results
#             if item["scores"][metric] is not None
#         ]

#         averages[metric] = (
#             float(np.mean(valid_scores))
#             if valid_scores else None
#         )

#     output = {
#         "total_questions": len(dataset),
#         "averages": averages,
#         "individual_results": results
#     }

#     with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
#         json.dump(output, file, indent=4)

#     print("\n========== FINAL RAGAS RESULTS ==========")

#     for metric, score in averages.items():
#         print(f"{metric}: {score}")

#     print("\nTotal Questions:", len(dataset))
#     print("Results saved to:", OUTPUT_PATH)


# if __name__ == "__main__":
#     asyncio.run(main())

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
OUTPUT_PATH = BASE_DIR / "ragas_scores_day20_retry.json"

MAX_RETRIES = 3
RETRY_DELAYS = [5, 10]

ENV_PATH = BASE_DIR.parent / ".env"
load_dotenv(ENV_PATH, override=True)

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set")

groq_client = AsyncOpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1"
)

evaluator_llm = llm_factory(
    "openai/gpt-oss-120b",
    provider="openai",
    client=groq_client
)

evaluator_embeddings = HuggingFaceEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

faithfulness = Faithfulness(llm=evaluator_llm)

answer_relevancy = AnswerRelevancy(
    llm=evaluator_llm,
    embeddings=evaluator_embeddings
)

context_precision = ContextPrecision(llm=evaluator_llm)

context_recall = ContextRecall(llm=evaluator_llm)


async def evaluate_with_retry(
    metric_name,
    metric,
    metric_args,
    question_id,
    failed_metrics
):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            result = await metric.ascore(**metric_args)

            if result.value is None:
                raise ValueError("Metric returned a null score")

            return result.value

        except Exception as error:
            print(
                f"{metric_name} error for {question_id} "
                f"(attempt {attempt}/{MAX_RETRIES}): {error}"
            )

            if attempt < MAX_RETRIES:
                delay = RETRY_DELAYS[attempt - 1]
                print(f"Retrying in {delay} seconds...")
                await asyncio.sleep(delay)
            else:
                failed_metrics.append({
                    "question_id": question_id,
                    "metric": metric_name,
                    "error": str(error),
                    "attempts": MAX_RETRIES
                })

                print(
                    f"{metric_name} failed for {question_id} "
                    f"after {MAX_RETRIES} attempts."
                )

                return None


async def main():

    print("\n========== RAGAS EVALUATION ==========\n")

    with open(INPUT_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []
    failed_metrics = []

    for item in dataset:

        question_id = item["id"]

        print(f"\nEvaluating: {question_id}")

        scores = {}

        scores["faithfulness"] = await evaluate_with_retry(
            "faithfulness",
            faithfulness,
            {
                "user_input": item["question"],
                "response": item["answer"],
                "retrieved_contexts": item["contexts"]
            },
            question_id,
            failed_metrics
        )

        scores["answer_relevancy"] = await evaluate_with_retry(
            "answer_relevancy",
            answer_relevancy,
            {
                "user_input": item["question"],
                "response": item["answer"]
            },
            question_id,
            failed_metrics
        )

        scores["context_precision"] = await evaluate_with_retry(
            "context_precision",
            context_precision,
            {
                "user_input": item["question"],
                "reference": item["ground_truth"],
                "retrieved_contexts": item["contexts"]
            },
            question_id,
            failed_metrics
        )

        scores["context_recall"] = await evaluate_with_retry(
            "context_recall",
            context_recall,
            {
                "user_input": item["question"],
                "retrieved_contexts": item["contexts"],
                "reference": item["ground_truth"]
            },
            question_id,
            failed_metrics
        )

        results.append({
            "id": question_id,
            "question": item["question"],
            "scores": scores
        })

        print("Scores:", scores)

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
        "individual_results": results,
        "failed_metrics": failed_metrics,
        "failed_metric_count": len(failed_metrics)
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\n========== FINAL RAGAS RESULTS ==========")

    for metric, score in averages.items():
        print(f"{metric}: {score}")

    print("\nTotal Questions:", len(dataset))
    print("Failed Metrics:", len(failed_metrics))
    print("Results saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    asyncio.run(main())