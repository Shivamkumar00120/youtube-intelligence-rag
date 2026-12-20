
from backend.app.generation.context_builder import ContextBuilder
from backend.app.generation.answer_generator import AnswerGenerator
from backend.app.generation.answer_validator import AnswerValidator
from backend.app.generation.citation_formatter import CitationFormatter


class GenerationPipeline:

    def __init__(self):

        self.context_builder = ContextBuilder()
        self.generator = AnswerGenerator()
        self.validator = AnswerValidator()
        self.citation_formatter = CitationFormatter()

    def generate_answer(
        self,
        question: str,
        documents: list,
    ) -> dict:

        if not documents:
            return {
                "question": question,
                "answer": (
                    "I could not find relevant information "
                    "in the available transcript."
                ),
                "citations": [],
                "status": "no_relevant_documents",
            }

        # Step 1: Build context.
        context_data = self.context_builder.build(documents)

        context = context_data["context"]
        sources = context_data["sources"]

        # Step 2: Generate answer.
        raw_answer = self.generator.generate(
            question=question,
            context=context,
        )

        # Step 3: Validate source IDs.
        validation = self.validator.validate(
            answer=raw_answer,
            sources=sources,
        )

        # Step 4: Convert source IDs to timestamp links.
        formatted = self.citation_formatter.format(
            answer=validation["answer"],
            sources=sources,
        )

        return {
            "question": question,
            "answer": formatted["answer"],
            "citations": formatted["citations"],
            "status": (
                "insufficient_evidence"
                if validation["is_no_answer"]
                else "success"
            ),
            "validation": {
                "valid_citations": validation["valid"],
                "cited_sources": validation["cited_sources"],
                "invalid_sources": validation["invalid_sources"],
            },
        }
