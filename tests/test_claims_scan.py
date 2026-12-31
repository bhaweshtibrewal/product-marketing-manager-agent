import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/product-marketing-manager-agent"
spec = importlib.util.spec_from_file_location("claims_scan", ROOT / "scripts/claims_scan.py")
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)
FILL = " We make a small tool for people who write the same letter on the first day of each month."


def run(*pages):
    with tempfile.TemporaryDirectory() as t:
        names = []
        for n, text in enumerate(pages):
            p = pathlib.Path(t, f"p{n}.html" if "<" in (text if isinstance(text, str) else "") else f"p{n}.txt")
            p.write_bytes(text if isinstance(text, bytes) else text.encode())
            names.append(str(p))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = cs.main(names)
        return code, buf.getvalue()


def test_each_kind_is_found():
    for text, kind in (("It cuts your costs by 40%.", "RESULT"), ("Trusted by many shops.", "USERS"), ("The fastest editor.", "BEST"), ("It never fails.", "ALWAYS"),
                       ("Your files are secure.", "SAFETY"), ("Cheaper than the others.", "COMPARED"), ("Free for small teams.", "FREE"),
                       ('"I could not work without this tool any more," says Ann.', "SAID"), ("A seamless flow.", "EMPTY")):
        code, out = run(text + FILL)
        assert code == 1 and kind in out, (kind, out)


def test_a_claim_over_two_lines_and_in_two_tags():
    out = run("<p>Trusted\n  by <b>1,234.50</b>\n thousand shops.</p><p>" + FILL + "</p>")[1]
    assert "Trusted by 1,234.50 thousand shops." in out


def test_text_in_scripts_and_styles_is_not_a_claim():
    code, out = run("<p>" + FILL + "</p><script>x='the best, never fails'</script><style>/* the only */</style>")
    assert code == 0 and "not proof" in out


def test_meta_description_and_picture_text_are_read():
    out = run('<meta name="description" content="The leading tool."><img alt="Loved by 500 teams"><p>' + FILL + "</p>")[1]
    assert "The leading tool." in out and "Loved by 500 teams" in out


def test_two_counts_on_two_pages():
    out = run("We have 2,000 teams." + FILL, "Over 1.400 teams use it." + FILL)[1]
    assert "TWO NUMBERS" in out and "2,000 in p0.txt" in out and "1,400 in p1.txt" in out
    assert "TWO NUMBERS" not in run("We have 2,000 teams." + FILL, "The 2,000 teams are happy." + FILL)[1]


def test_a_link_beside_the_claim_is_only_a_link():
    out = run('<p>It cuts costs by 40%. <a href="https://example.org/study">See</a></p><p>' + FILL + "</p>")[1]
    assert "a link stands beside it: open it" in out


def test_nothing_read_is_never_clean():
    assert run("")[0] == 2
    assert run('<html><body><div id="root"></div></body></html>')[0] == 2
    assert cs.main(["/no/such/page.html"]) == 2
    code, out = run(FILL, "short")
    assert code == 1 and "NOT READ" in out


def test_utf16_page():
    assert "BEST" in run(("The fastest editor." + FILL).encode("utf-16"))[1]


def test_worked_example_shows_what_the_script_prints():
    buf = io.StringIO()
    d = ROOT / "scripts/sample"
    with contextlib.redirect_stdout(buf):
        assert cs.main([str(d / "home-before.html"), str(d / "about.txt")]) == 1
    text = (ROOT / "references/one-sitting-rewrite.md").read_text().replace("\\|", "|")
    for line in buf.getvalue().splitlines():
        if line[:1].isdigit() and '. "' in line:
            assert line.split('. "', 1)[1].rstrip('"').strip('"') in text, line
    assert "TWO NUMBERS FOR THE SAME THING, freelancers: 2,000 in home-before.html, line 3; 1,400 in about.txt, line 3" in text
