"""Render the linear data structures study guide in both course editions."""
import html
import re
from textwrap import dedent

SOURCE = "guides/linear_structures.py"
TEST_MODULE = "guides.test_linear_structures"
RUN = "python -m guides.linear_structures"
EXPECTED = """list / array: [10, 15, 30] [100, 107, 110]
singly reversed: [30, 20, 10]
doubly reversed traversal: ['C', 'A']
circular front: A | remaining: ['B', 'C']
stack vs queue: B A
deque: ('A', 'D', ['B', 'C'])
ring after wrap: ['B', 'C', 'D']
balanced brackets: True
sliding maxima: [7, 7, 8]
"""


def read_snippets(source):
    fragments = {}
    markers = list(re.finditer(r"^# ([a-z-]+)$", source, re.M))
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(source)
        fragments[marker[1]] = source[marker.end():end].strip()
    return fragments


def ring_demo():
    return """
<section id="ring-demo" aria-labelledby="ring-demo-title">
  <h3 id="ring-demo-title">Try the ring queue</h3>
  <p>Use three slots. Fill them, dequeue once, then enqueue again to reuse slot 0.</p>
  <button class="button" type="button" data-enqueue>Enqueue A</button>
  <button class="button" type="button" data-dequeue disabled>Dequeue</button>
  <pre tabindex="0" data-ring-state>Slots (0, 1, 2): [_, _, _]
Front index: 0 | Next write index: 0 | Size: 0/3
FIFO order: []</pre>
  <p data-ring-message role="status"></p>
</section>
<script src="assets/ring-queue.js" defer></script>
"""


def render(guide, chapters, source, repo, inline, pre, fence):
    fragments = read_snippets(source)
    source_url = f"{repo}/blob/main/{SOURCE}"
    def paragraphs(lines):
        return "".join(f"<p>{inline(line)}</p>" for line in lines)

    toc = "".join(f'<li><a href="#{chapter["id"]}">{html.escape(chapter["title"])}</a></li>' for chapter in chapters)
    website = [
        f'<p class="eyebrow">Study guide</p><h1>{html.escape(guide["title"])}</h1>',
        f'<p class="lead">{inline(guide["summary"])}</p>', paragraphs(guide["intro"]),
        f'<nav aria-label="In this guide"><h2>In this guide</h2><ul>{toc}'
        '<li><a href="#complexity">Complexity comparison</a></li>'
        '<li><a href="#exercises">Worked practice</a></li></ul></nav>',
        f'<h2 id="run">Run the examples</h2>{pre(RUN)}',
        f'<p><a href="{source_url}">Open the complete Python file</a></p>',
        f'<details><summary>Expected output</summary>{pre(EXPECTED)}</details>',
    ]
    markdown = [f"# {guide['title']}", guide["summary"], *guide["intro"], "## Run the examples",
                f"[Complete Python source](../{SOURCE}) · [Tests](../guides/test_linear_structures.py)",
                fence(RUN, "sh"), "### Expected output", fence(EXPECTED)]
    for chapter in chapters:
        code = fragments[chapter["code"]]
        website.extend([
            f'<h2 id="{chapter["id"]}">{html.escape(chapter["title"])}</h2>',
            paragraphs(chapter["notes"]), '<h3>Trace the operation</h3>', pre(chapter["trace"]),
        ])
        if chapter["code"] == "ring":
            website.append(ring_demo())
        website.extend(["<h3>Code</h3>", pre(code), "<h3>How the code works</h3>",
                        paragraphs(chapter["explanation"])])
        markdown.extend([f"## {chapter['title']}", *chapter["notes"], "### Trace the operation",
                         fence(chapter["trace"]), "### Code", fence(code, "python"),
                         "### How the code works", *chapter["explanation"]])

    headings = guide["comparison"]["headings"]
    rows = guide["comparison"]["rows"]
    website.append('<h2 id="complexity">Complexity comparison</h2>'
                   '<div class="table-scroll"><table><thead><tr>'
                   + "".join(f'<th scope="col">{inline(cell)}</th>' for cell in headings)
                   + "</tr></thead><tbody>"
                   + "".join("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in row) + "</tr>" for row in rows)
                   + "</tbody></table></div>")
    table = [headings, ["---"] * len(headings), *rows]
    markdown.extend(["## Complexity comparison",
                     "\n".join("| " + " | ".join(row) + " |" for row in table)])

    website.append('<h2 id="exercises">Worked practice</h2><p>Predict the result before opening each solution.</p>')
    markdown.append("## Worked practice")
    for number, problem in enumerate(guide["practice"], 1):
        code = fragments[problem["code"]]
        if "selection" in problem:
            code = dedent(code[code.index(problem["selection"]):])
        title = f"{number}. {problem['title']}"
        website.append(
            f'<article class="problem"><h3>{html.escape(title)}</h3><p>{inline(problem["question"])}</p>'
            f'<p><strong>Test cases</strong> {inline(problem["cases"])}</p>'
            f'<details><summary>Hint</summary><p>{inline(problem["hint"])}</p></details>'
            f'<details><summary>Worked solution</summary><p>{inline(problem["answer"])}</p>'
            f'{pre(code)}</details></article>'
        )
        markdown.extend([f"### {title}", problem["question"], f"**Test cases** {problem['cases']}",
                         f"<details><summary>Hint</summary>\n\n{problem['hint']}\n\n</details>",
                         "<details><summary>Worked solution</summary>\n\n" + problem["answer"]
                         + "\n\n" + fence(code, "python") + "\n</details>"])
    markdown.extend(["## Verify the examples", fence(f"python -m {TEST_MODULE}", "sh"), "## References",
                     "\n".join(f"- [{label}]({url})" for label, url in guide["references"])])
    website.append(f'<h2>Verify the examples</h2>{pre(f"python -m {TEST_MODULE}")}'
                   f'<p><a href="{source_url}">Open the complete Python file</a></p><h2>References</h2><ul>'
                   + "".join(f'<li><a href="{html.escape(url)}">{html.escape(label)}</a></li>'
                             for label, url in guide["references"]) + "</ul>")
    return "\n\n".join(markdown) + "\n", "".join(website)
