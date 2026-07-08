"""The HN matching heuristic is the main false-positive risk in sourcing — pin it down."""

from pipeline.sources.hn import is_match, website_domain


def hit(title="", url=""):
    return {"title": title, "url": url}


def test_domain_extraction():
    assert website_domain("https://www.tryegress.com/pricing") == "tryegress.com"
    assert website_domain("https://app.example.io") == "app.example.io"
    assert website_domain("") == ""


def test_name_must_match_as_whole_word():
    assert is_match(hit(title="Show HN: Egress – automate dental claims"), "Egress", "")
    assert not is_match(hit(title="Egressive traffic patterns in k8s"), "Egress", "")
    assert is_match(hit(title="launching EGRESS today"), "Egress", "")  # case-insensitive


def test_multiword_names():
    assert is_match(hit(title="Egress Health raises seed round"), "Egress Health", "")
    assert not is_match(hit(title="Egress and health tech"), "Egress Health", "")


def test_domain_match_including_www_and_subdomains():
    assert is_match(hit(url="https://www.tryegress.com/blog"), "X", "tryegress.com")
    assert is_match(hit(url="https://docs.tryegress.com"), "X", "tryegress.com")
    assert not is_match(hit(url="https://nottryegress.com"), "X", "tryegress.com")


def test_no_signal_no_match():
    assert not is_match(hit(title="Unrelated story", url="https://other.com"), "TestCo", "testco.com")
