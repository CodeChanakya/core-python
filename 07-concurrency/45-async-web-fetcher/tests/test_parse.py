import pytest

from fetcher.parse import extract_links, extract_title


@pytest.mark.parametrize("html, title", [
    ("<title>Home</title>", "Home"),
    ("<html><head><title>  Spaced  </title></head></html>", "Spaced"),
    ("<p>no title</p>", None),
    ("<title></title>", None),
    ("<title>   </title>", None),
    ("<TITLE>Upper</TITLE>", "Upper"),
    ("", None),
])
def test_titles(html, title):
    assert extract_title(html) == title


def test_links_are_sorted_unique_and_stay_on_the_site():
    html = '<a href="/b">b</a><a href="/a">a</a><a href="/b">again</a>'
    assert extract_links(html, "/") == ["/a", "/b"]


@pytest.mark.parametrize("href", ["https://other.example/x", "http://other.example", "//cdn.example/x.js",
                                  "mailto:a@b.test", "#top", "javascript:void(0)", ""])
def test_links_that_are_left_out(href):
    assert extract_links(f'<a href="{href}">x</a>', "/page") == []


def test_relative_links_are_resolved_against_the_current_page():
    assert extract_links('<a href="../products">x</a>', "/products/desk") == ["/products"]
    assert extract_links('<a href="lamp">x</a>', "/products/") == ["/products/lamp"]
    assert extract_links('<a href="/abs">x</a>', "/deep/er/page") == ["/abs"]


def test_a_link_to_the_same_page_is_left_out():
    assert extract_links('<a href="/about">me</a><a href="/about#team">me</a>', "/about") == []


def test_fragments_and_queries_are_dropped():
    assert extract_links('<a href="/p?page=2#x">x</a>', "/") == ["/p"]


def test_anchors_without_href_are_ignored():
    assert extract_links('<a name="top">x</a><a href="/ok">y</a>', "/") == ["/ok"]
