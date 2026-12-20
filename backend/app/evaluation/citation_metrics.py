
import re


def calculate_citation_metrics(answer, citations, sources):

    valid_source_ids = {
        source["source_id"]
        for source in sources
    }

    cited_ids = set(
        re.findall(r"\[S(\d+)\]", answer)
    )

    cited_ids = {
        f"S{source_id}"
        for source_id in cited_ids
    }

    invalid_ids = cited_ids - valid_source_ids

    valid_ids = cited_ids & valid_source_ids

    citation_count = len(cited_ids)

    citation_validity = (
        len(valid_ids) / citation_count
        if citation_count else 0.0
    )

    citation_coverage = (
        1.0 if citation_count > 0 else 0.0
    )

    return {
        "citation_validity": citation_validity,
        "citation_coverage": citation_coverage,
        "valid_citation_count": len(valid_ids),
        "invalid_citation_count": len(invalid_ids),
        "invalid_source_ids": sorted(invalid_ids),
    }
