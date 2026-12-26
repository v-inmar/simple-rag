"""Opt-in live model check using only synthetic data. Never touches the database."""
from .provider import answer, embed


def main():
    passage = "The test workshop starts on 18 April."
    question = "Which month does the workshop start?"
    vectors = embed([passage, question])
    if len(vectors) != 2:
        raise RuntimeError("Embedding count mismatch")
    result = answer(question, [dict(document_id="synthetic", filename="sample.txt",
                                    content=passage, page=None)])
    if not result["citations"] or "april" not in result["answer"].lower():
        raise RuntimeError("Expected a cited answer naming April")
    print("Synthetic OpenAI embedding and citation checks passed.")


if __name__ == "__main__":
    main()
