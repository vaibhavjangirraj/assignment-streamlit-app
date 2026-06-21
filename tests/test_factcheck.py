from factcheck import Evidence, extract_candidate_claims, verify_claim


def test_extract_candidate_claims_prioritizes_quantified_sentences():
    text = (
        "Our product is useful for marketers. "
        "The market reached $12.5 billion in 2025, according to the report. "
        "Customers like easy dashboards. "
        "Revenue grew 42% year over year in 2024."
    )

    claims = extract_candidate_claims(text, max_claims=3)

    assert len(claims) == 2
    assert "$12.5 billion" in claims[0] or "$12.5 billion" in claims[1]
    assert "42%" in claims[0] or "42%" in claims[1]


def test_verify_claim_marks_numeric_match_verified():
    def fake_search(query: str, max_results: int):
        return [
            Evidence(
                title="Example market report",
                url="https://example.com/report",
                snippet="The market reached $12.5 billion in 2025 after two years of growth.",
            )
        ]

    report = verify_claim("The market reached $12.5 billion in 2025.", search_func=fake_search)

    assert report.status == "Verified"
    assert "$12.5 billion" in report.matched_quantities


def test_verify_claim_marks_conflicting_quantity_inaccurate():
    def fake_search(query: str, max_results: int):
        return [
            Evidence(
                title="Example market report",
                url="https://example.com/report",
                snippet="The market reached $8.2 billion in 2025, not the larger forecast once expected.",
            )
        ]

    report = verify_claim("The market reached $12.5 billion in 2025.", search_func=fake_search)

    assert report.status == "Inaccurate"
    assert "$8.2 billion" in report.alternative_quantities
