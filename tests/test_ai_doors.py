import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/head-of-seo-agent/scripts"
spec = importlib.util.spec_from_file_location("ai_doors", ROOT / "ai_doors.py")
ad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ad)


def f(text, encoding="utf-8"):
    t = tempfile.NamedTemporaryFile("wb", delete=False)
    t.write(text.encode(encoding))
    t.close()
    return t.name


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = ad.main(list(argv))
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue() + err.getvalue()


def door(out, name):
    return next(line for line in out.splitlines() if line.startswith(name))[30:40].strip()


OPEN = "User-agent: *\nAllow: /\n"
LINE = '203.0.113.9 - - [30/Dec/2026:08:00:11 +0000] "GET {p} HTTP/1.1" {s} 1,234 "-" "x (compatible; {b}/1.0; +https://example.com)"\n'


def test_sample_site():
    s = ROOT / "sample-site"
    code, out = run("--robots", str(s / "robots.txt"), "--page", str(s / "home.html"), "--log", str(s / "access.log"))
    assert code == 1 and door(out, "ChatGPT") == "REFUSED" and door(out, "Gemini") == "SHUT" and door(out, "Copilot") == "SHUT"
    assert door(out, "Perplexity") == "open" and "3 not open" in out and "anthropic-ai" in out and "203.0" not in out


def test_all_open_and_no_robots():
    assert run("--robots", f(OPEN))[0] == 0
    assert run("--no-robots")[0] == 0
    assert run("--robots", f(OPEN, "utf-8-sig"))[0] == 0 and run("--robots", f(OPEN, "utf-16"))[0] == 0


def test_block_all_shuts_all():
    out = run("--robots", f("User-Agent: *\r\nDISALLOW: /\r\n"))[1]
    assert "10 not open" in out and "allowed: none" in out


def test_longest_match_and_allow_wins_a_tie():
    g, _ = ad.parse_robots("User-agent: *\nDisallow: /shop\nAllow: /shop/open\nDisallow: /*.pdf$\nAllow: /p\nDisallow: /p\n")
    assert not ad.verdict(g, "Googlebot", "/shop/x")[0] and ad.verdict(g, "Googlebot", "/shop/open/1")[0]
    assert not ad.verdict(g, "Googlebot", "/a/b.pdf")[0] and ad.verdict(g, "Googlebot", "/a/b.pdf?x")[0]
    assert ad.verdict(g, "Googlebot", "/p")[0]


def test_own_group_replaces_star_and_groups_add_up():
    g, _ = ad.parse_robots("User-agent: *\nDisallow: /\n\nUser-agent: GPTBot\nUser-agent: Googlebot\nDisallow: /a\n\nUser-agent: googlebot\nDisallow: /b\n")
    assert ad.verdict(g, "Googlebot", "/")[0] and not ad.verdict(g, "Googlebot", "/a")[0] and not ad.verdict(g, "Googlebot", "/b")[0]
    assert ad.verdict(g, "Applebot", "/")[0]  # Apple: follows Googlebot's rules when it is not named
    assert not ad.verdict(g, "PerplexityBot", "/")[0]


def test_empty_disallow_opens():
    g, _ = ad.parse_robots("User-agent: *\nDisallow:\n")
    assert ad.verdict(g, "Bingbot", "/")[0]


def test_one_line_file_is_not_all_good():
    code, out = run("--robots", f("User-agent: * Disallow: / Sitemap: https://example.com/s.xml"))
    assert code == 1 and "more than one name" in out


def test_bad_inputs_stop():
    assert run("--robots", "no-such-file")[0] == 2
    assert run("--robots", f("<!doctype html><html><p>Home</p></html>"))[0] == 2
    assert run("--robots", f("hello there"))[0] == 2
    assert run()[0] == 2
    assert run("--no-robots", "--page", f("just text"))[0] == 2
    assert run("--no-robots", "--headers", f("nothing here"))[0] == 2
    assert run("--no-robots", "--log", f(""))[0] == 2
    assert run("--no-robots", "--log", f("one\ntwo\n"))[0] == 2


def test_page_tags_and_headers():
    page = "<html><head><meta charset=x><title>t</title><META NAME='Robots' CONTENT='NoSnippet, max-image-preview:large'></head><body><p></body></html>"
    out = run("--no-robots", "--page", f(page))[1]
    assert door(out, "Google AI") == "SHUT" and door(out, "Siri") == "SHUT" and door(out, "Copilot") == "open"
    out = run("--no-robots", "--headers", f("HTTP/2 200\nx-robots-tag: bingbot: noarchive\n"))[1]
    assert door(out, "Copilot") == "SHUT" and door(out, "Google AI") == "open"
    out = run("--no-robots", "--headers", f("HTTP/2 200\nX-Robots-Tag: noarchive, nocache\n"))[1]
    assert door(out, "Copilot") == "open"
    out = run("--no-robots", "--headers", f("HTTP/2 200\nX-Robots-Tag: max-snippet:0\n"))[1]
    assert door(out, "Google AI") == "SHUT"


def test_log_formats_agree():
    rows = [("/", 403), ("/a", 403), ("/b", 200)]
    combined = "".join(LINE.format(p=p, s=s, b="PerplexityBot") for p, s in rows)
    js = "\n".join(json.dumps({"ClientRequestURI": p, "EdgeResponseStatus": s, "OriginResponseStatus": 0, "ClientRequestUserAgent": "x PerplexityBot/1.0"}) for p, s in rows)
    table = "time,path,status code,user agent\n" + "".join(f'"30 Dec 2026, 08:00",{p},{s},"Mozilla/5.0 (KHTML, like Gecko; PerplexityBot/1.0)"\n' for p, s in rows)
    for text in (combined, js, table):
        code, out = run("--no-robots", "--log", f(text))
        assert door(out, "Perplexity") == "REFUSED" and "2 of 3" in out and code == 1, out


def test_robots_fetch_alone_is_not_a_visit():
    out = run("--no-robots", "--log", f(LINE.format(p="/robots.txt", s=403, b="OAI-SearchBot")))[1]
    assert door(out, "ChatGPT") == "open"


def test_csv_without_status_stops():
    assert run("--no-robots", "--log", f("path,user agent\n/,OAI-SearchBot\n"))[0] == 2


def test_a_rule_with_many_stars_costs_no_extra_time():
    import time
    start = time.perf_counter()
    text = "User-agent: *\nDisallow: /" + "a" * 5000 + "\n\nUser-agent: GPTBot\nDisallow: /" + "*a" * 2000 + "*b\n"
    code, out = run("--robots", f(text))
    assert code == 1 and "'gptbot' has its own group" in out and time.perf_counter() - start < 10


def test_stars_and_the_end_mark():
    for rule, path, want in (("/a*b", "/axxb/c", True), ("/a*b$", "/axxb/c", False), ("/a*b$", "/axbxb", True), ("/a$", "/a", True), ("/a$", "/ab", False),
                             ("*.pdf$", "/x.pdf", True), ("/ab*b$", "/ab", False), ("/*$", "/x", True), ("*", "/", True), ("/a*c*b", "/abc", False)):
        assert ad.matches(rule, path) == want, (rule, path)


def test_robots_txt_cannot_steer_the_screen():
    code, out = run("--robots", f("User-agent: *\nDisallow: /\x1b[2J\u200b*\nDisallow: *\x1b[1m\nno rule \x1b[3m\nDisallow: x\x1b[4m\n"))
    assert code == 1 and "line 5" in out and not any(c in out for c in "\x1b\u200b"), repr(out)


# Found by running the script on ordinary files on 2 January 2027.
H = "HTTP/2 200\n"


def test_a_header_with_a_preview_size_or_a_date_first():
    for value in ("max-image-preview:large, nosnippet", "max-video-preview: 5, nosnippet", "max-snippet: 0", "max-snippet:0", "max-snippet: 0, max-image-preview: none",
                  "unavailable_after: 25 Jun 2030 15:00:00 PST, nosnippet", "otherbot: noindex, googlebot: nosnippet", "googlebot: max-snippet: 0"):
        out = run("--no-robots", "--headers", f(H + f"X-Robots-Tag: {value}\n"))[1]
        assert door(out, "Google AI") == "SHUT" and door(out, "Copilot") == "open", (value, out)
    for value in ("max-snippet: 50, max-image-preview:large", "max-image-preview: none", "max-snippet:0.5", "otherbot: nosnippet, noindex", "max-snippet: -1", "max-snippet: 05"):
        assert run("--no-robots", "--headers", f(H + f"X-Robots-Tag: {value}\n"))[0] == 0, value
    page = '<html><head><title>x</title><meta name="robots" content="index, max-snippet: 0"></head><body><p>x</p></body></html>'
    assert door(run("--no-robots", "--page", f(page))[1], "Google AI") == "SHUT"


def test_the_headers_of_a_redirect_are_not_the_page():
    for text in ("HTTP/2 301\nlocation: https://www.example.com/\n", "HTTP/1.1 403 Forbidden\nserver: x\n"):
        code, out = run("--no-robots", "--headers", f(text))
        assert code == 2 and "not the headers of the page" in out, out
    chain = "HTTP/2 301\r\nx-robots-tag: noindex\r\n\r\nHTTP/2 200\r\nserver: x\r\n"
    assert run("--no-robots", "--headers", f(chain))[0] == 0
    assert run("--no-robots", "--headers", f("X-Robots-Tag: noindex\n"))[0] == 1


def test_a_bot_name_in_an_address_is_not_a_visit_of_that_bot():
    human = '1.1.1.1 - - [x] "GET /blog/gptbot HTTP/1.1" 403 12 "https://example.com/?q=PerplexityBot" "Mozilla/5.0 Safari/605.1"\n'
    code, out = run("--no-robots", "--log", f(human * 3))
    assert code == 0 and door(out, "Perplexity") == "open" and "GPTBot:" not in out, out
    extra = '1.1.1.1 - - [x] "GET / HTTP/1.1" 403 12 "-" "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)" "203.0.113.1" 0.01\n'
    host = '1.1.1.1 - - [x] "GET / HTTP/1.1" 403 12 "example.com" "https://a.example/" "PerplexityBot/1.0"\n'
    bare = '1.1.1.1 "PerplexityBot/1.0" "GET / HTTP/1.1" 403 12\n'
    for text in (extra, host, bare):
        assert door(run("--no-robots", "--log", f(text))[1], "Perplexity") == "REFUSED", text


def test_robots_fetches_are_known_in_every_log_format():
    for make in (lambda p, s: {"request_uri": p, "status": s, "http_user_agent": "PerplexityBot/1.0"},
                 lambda p, s: {"request": f"GET {p} HTTP/1.1", "status": s, "http_user_agent": "PerplexityBot/1.0"},
                 lambda p, s: {"httpRequest": {"requestUrl": "https://example.com" + p, "status": s, "userAgent": "PerplexityBot/1.0", "referer": "https://example.com/robots.txt"}}):
        rows = [make("/robots.txt", 200)] * 5 + [make("/", 403)] * 2
        out = run("--no-robots", "--log", f("\n".join(map(json.dumps, rows))))[1]
        assert door(out, "Perplexity") == "REFUSED" and "2 of 2" in out, out


def test_a_json_list_is_read_in_full():
    rows = [{"status": s, "userAgent": "PerplexityBot/1.0", "path": "/"} for s in (403, 403, 200)]
    for text in (json.dumps(rows), json.dumps(rows, indent=1), "[\n" + ",\n".join(map(json.dumps, rows)) + "\n]"):
        out = run("--no-robots", "--log", f(text))[1]
        assert "2 of 3" in out and "3 lines, 0 not readable" in out, out
    out = run("--no-robots", "--log", f(json.dumps(rows + ["x", 7, None])))[1]
    assert "6 lines, 3 not readable" in out, out


def test_a_bot_asked_to_pay_is_turned_away():
    for status in (402, 444, 451):
        out = run("--no-robots", "--log", f(LINE.format(p="/", s=status, b="PerplexityBot")))[1]
        assert door(out, "Perplexity") == "REFUSED", status


def test_a_mistyped_rule_name_is_named():
    for line in ("Disalow: /", "Dissallow: /", "Useragent: GPTBot", "Alow: /"):
        code, out = run("--robots", f("User-agent: *\nDisallow: /x\n" + line + "\n"))
        assert code == 1 and "line 3" in out and "is not a rule name" in out, (line, out)
    code, out = run("--robots", f("User-agent: PerplexityBot*\nDisallow: /\n"))
    assert code == 1 and "line 1" in out and "holds a *" in out, out
    for line in ("Crawl-delay: 5", "Host: example.com", "Content-Signal: search=yes", "Sitemap: https://example.com/s.xml", "Noindex: /a", "Clean-param: a /b"):
        assert run("--robots", f("User-agent: *\nDisallow: /x\n" + line + "\n"))[0] == 0, line


def test_letters_outside_english_match_in_both_spellings():
    for rule, path in (("/café", "/caf%C3%A9"), ("/caf%c3%a9", "/café/menu"), ("/caf%C3%A9$", "/café")):
        g, _ = ad.parse_robots(f"User-agent: *\nDisallow: {rule}\n")
        assert not ad.verdict(g, "Googlebot", path)[0], (rule, path)
    g, _ = ad.parse_robots("User-agent: *\nDisallow: /a%2Fb\n")
    assert ad.verdict(g, "Googlebot", "/a/b")[0]  # an encoded slash is another address
