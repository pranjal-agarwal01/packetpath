# SCRIPT v1 — sd25-google-search (2026-10-30)

**Topic:** How Google Search finds a page: crawl, index, rank (TOPICS.md episode 025)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Your Google search doesn't search the web. It searches Google's index." Scores 76.4 with `tools/ig/hookscore.py`.

Fact check:
- Simplified, from Google Search Central, "In-depth guide to how Google Search works".
- Three stages: crawling, indexing, serving search results. Search looks up the index, not the live web.
- URL discovery: links from known pages, and sitemaps submitted by site owners.
- Googlebot fetches pages and renders them with a recent version of Chrome, running JavaScript.
- Indexing analyses the content and stores it in the Google index, "a large database"; duplicates are clustered and a canonical page is picked, the one that may be shown in results.
- Serving: relevance from many factors, which can include the user's location, language and device.

---

## Line 1

    Your Google search doesn't search the web. It searches Google's index.

## Line 2

    First, Google finds pages, by following links from pages it knows, and from sitemaps sites send in.

## Line 3

    Then Googlebot crawls them: it downloads each page and runs it, like a browser would.

## Line 4

    Next, indexing. Google works out what each page is about, and stores it in a giant database.

## Line 5

    Copies of the same page are grouped, and one is picked to show in results.

## Line 6

    When you search, Google ranks the matching pages, using signals like your language and location.

## Line 7

    Find, crawl, index, rank. Most of the work happens before you even type.

## Line 8

    Save this for your interview, and follow for part twenty-six.
