
import re


class AnswerValidator:

    NO_ANSWER_MESSAGE = (
        "The provided transcript does not contain enough information "
        "to answer this question."
    )

    def validate(self, answer: str, sources: list) -> dict:

        valid_source_ids = {
            source["source_id"] for source in sources
        }

        cited_ids = set(
            re.findall(r"\[S(\d+)\]", answer)
        )

        cited_ids = {f"S{source_id}" for source_id in cited_ids}

        invalid_ids = cited_ids - valid_source_ids

        # Remove citations that do not exist.
        for invalid_id in invalid_ids:
            answer = answer.replace(f"[{invalid_id}]", "")

        is_no_answer = (
            self.NO_ANSWER_MESSAGE.lower() in answer.lower()
        )

        return {
            "answer": answer.strip(),
            "valid": len(invalid_ids) == 0,
            "cited_sources": sorted(cited_ids & valid_source_ids),
            "invalid_sources": sorted(invalid_ids),
            "is_no_answer": is_no_answer,
        }
