# this piece of code checks if the text exists, order is preserved,
# page numbers, metadata are present
# all of this is constraint based testing and not content based
# we are testing for invariants and not the exact outputs required

import json
from ingestion.loader import load_outline


def _run_common_tests(file_path: str, expectations: dict):
    result = load_outline(file_path)

    # basic structure checks
    assert "raw_text" in result
    assert "blocks" in result
    assert "metadata" in result
    assert len(result["raw_text"]) > 0
    assert len(result["blocks"]) > 0

    combined = result["raw_text"]
    meta = result["metadata"]

    # metadata expectations
    for field in expectations["required_metadata"]:
        assert field in meta

    # minimum page expectation
    assert meta["page_count"] >= expectations["min_pages"]

    # section expectations, the empty array lets it skip expecttaions
    for keyword in expectations.get("must_contain_sections", []):
        assert keyword.lower() in combined.lower()


    # keyword expectations
    for keyword in expectations.get("must_contain_keywords", []):
        assert keyword.lower() in combined.lower()


def test_pdf_loader():
    with open("test_data/expected_results/loader_expectations.json") as f:
        expectations = json.load(f)

    _run_common_tests(
        "test_data/outlines/outline1.pdf",
        expectations["outline1.pdf"]
    )

    # page order test is only meaningful for paginated formats
    result = load_outline("test_data/outlines/outline1.pdf")
    pages = [b["source"]["page"] for b in result["blocks"]]
    assert pages == sorted(pages)


def test_docx_loader():
    with open("test_data/expected_results/loader_expectations.json") as f:
        expectations = json.load(f)

    _run_common_tests(
        "test_data/outlines/outline1.docx",
        expectations["outline1.docx"]
    )


def test_html_loader():
    with open("test_data/expected_results/loader_expectations.json") as f:
        expectations = json.load(f)

    _run_common_tests(
        "test_data/outlines/outline1.html",
        expectations["outline1.html"]
    )
