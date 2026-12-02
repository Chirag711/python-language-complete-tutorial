"""Build the static course site and its GitHub Markdown reading edition."""
import argparse
import html
import json
from pathlib import Path
import re

from linear_guide import SOURCE as LINEAR_SOURCE, render as render_linear_guide

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def inline(text):
    return "".join(
        f"<code>{html.escape(piece)}</code>" if index % 2 else html.escape(piece)
        for index, piece in enumerate(text.split(chr(96)))
    )


def pre(source):
    return '<pre tabindex="0"><code>' + html.escape(source.strip()) + "</code></pre>"


def fence(source, lang="text"):
    ticks = chr(96) * 3
    return f"{ticks}{lang}\n{source.rstrip()}\n{ticks}\n"


def write(path, contents, check):
    if check:
        if not path.is_file() or path.read_text(encoding="utf-8") != contents:
            raise SystemExit(f"Generated file out of date: {path.relative_to(ROOT)}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8", newline="\n")


def heading(title):
    return html.escape(title)


def page(title, content, meta, sidebar, stylesheet=None):
    name = heading(meta["name"])
    extra_css = f'<link rel="stylesheet" href="{stylesheet}">' if stylesheet else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading(title)} | {name} tutorial</title>
<meta name="description" content="{heading(meta['description'])}">
<link rel="stylesheet" href="assets/course.css">{extra_css}<script src="assets/course.js" defer></script></head>
<body class="{meta['theme']}"><a class="skip" href="#content">Skip to content</a>
<header class="top"><div class="frame"><a class="brand" href="index.html">{name}<span> / Tutorial</span></a>
<nav aria-label="Primary"><a href="index.html#curriculum">Lessons</a><a href="practice.html">Practice</a><a href="project.html">Capstone</a><a href="{meta['repo']}">GitHub</a></nav></div></header>
<div class="layout">{sidebar}<main id="content">{content}</main></div>
<footer><div class="frame">Course source and examples on <a href="{meta['repo']}">GitHub</a>.</div></footer>
</body></html>
"""


def sidebar(lessons, current):
    items = "".join(
        f'<li><a {"aria-current=page" if number == current else ""} href="lesson-{number:02}.html">{heading(item["title"])}</a></li>'
        for number, item in enumerate(lessons, 1)
    )
    return f'<aside aria-label="Lesson navigation"><details open><summary>Course contents</summary><ol>{items}</ol></details></aside>'


def build(meta, lessons, practice, project, check):
    lang = meta["language"]
    files = sorted((ROOT / "examples").glob("*"))
    assert len(files) == len(lessons), "Each lesson must have one example"
    assert len(practice) >= 18 and len({item["title"] for item in practice}) == len(practice)
    md = [f"# {meta['name']} Programming from Basics to Advanced\n",
          meta["description"], f"[Read the public tutorial website]({meta['site']})",
          "## Setup and verification", meta["setup"], fence(meta["start"], "sh"),
          "From the repository root, run " + chr(96) + "python tools/check.py" + chr(96)
          + " to verify the examples, solutions, and capstone. Run " + chr(96)
          + "python tools/build_site.py" + chr(96) + " after editing source content.",
          "## Course map"]
    cards = []
    stage_names = ("Foundations", "Intermediate", "Advanced")
    stage_names_for_page = {1: stage_names[0], 6: stage_names[1], 11: stage_names[2]}
    for number, (item, source_file) in enumerate(zip(lessons, files), 1):
        title = item["title"]
        source = source_file.read_text(encoding="utf-8")
        rel = source_file.relative_to(ROOT).as_posix()
        markdown_filename = f"lesson-{number:02}.md"
        site_filename = f"lesson-{number:02}.html"
        md.append(f"{number}. [{title}](lessons/{markdown_filename})")
        if number in stage_names_for_page:
            cards.append(f'<h3>{stage_names_for_page[number]}</h3>')
        cards.append(f'<li class="card" data-lesson><a href="{site_filename}"><strong>{heading(title)}</strong><span>{inline(item["summary"])}</span></a></li>')
        paragraphs = "\n".join(f'<p>{inline(line)}</p>' for line in item["explain"])
        footer = []
        if number > 1:
            footer.append(f'<a href="lesson-{number-1:02}.html">Previous lesson</a>')
        if number < len(lessons):
            footer.append(f'<a href="lesson-{number+1:02}.html">Next lesson</a>')
        practice_id = item["practice"]
        lesson_html = (
            f'<p class="eyebrow">Lesson {number} of {len(lessons)}</p><h1>{heading(title)}</h1>'
            f'<p class="lead">{inline(item["summary"])}</p><h2>How it works</h2>{paragraphs}'
            f'<h2>Run the example</h2>{pre(item["run"])}{pre(source)}'
            f'<h3>Expected output</h3>{pre(item["out"])}'
            f'<h2>Trace the result</h2><p>{inline(item["trace"])}</p>'
            f'<h2>A mistake to debug</h2><p>{inline(item["trap"])}</p>'
            f'<h2>Try it</h2><p>{inline(item["try"])}</p>'
            f'<p><a href="practice.html#p{practice_id:02}">Open a worked problem</a> · '
            f'<a href="{meta["repo"]}/blob/main/{rel}">View source on GitHub</a></p>'
            '<nav class="pager" aria-label="Adjacent lessons">' + "".join(footer) + '</nav>'
        )
        write(DOCS / site_filename, page(title, lesson_html, meta, sidebar(lessons, number)), check)
        lesson_md = [
            f"# {number:02} · {title}\n", item["summary"], "## How it works", *item["explain"],
            f"## Run the example\n\n[Source file](../{rel})", fence(item["run"], "sh"),
            fence(source, lang), "### Expected output", fence(item["out"]),
            "## Trace the result", item["trace"], "## A mistake to debug", item["trap"],
            "## Try it", item["try"], f"[Practice problem P{practice_id:02}](../practice/questions.md#p{practice_id:02})",
        ]
        write(ROOT / "lessons" / markdown_filename, "\n\n".join(lesson_md).rstrip() + "\n", check)
    md.extend(["\n## Practice and project",
               f"- [{len(practice)} logic-building questions](practice/questions.md)",
               "- [Worked answers and solution code](practice/solutions.md)",
               f"- [{project['title']} capstone](project/README.md)",
               f"- [Official language reference]({meta['reference']})"])
    md.extend(["## Study guides", "- [Linear data structures in Python](lessons/linear-data-structures.md)"])
    write(ROOT / "README.md", "\n\n".join(md) + "\n", check)

    header = (
        f'<section class="hero"><p class="eyebrow">{heading(meta["baseline"])}</p><h1>Learn {heading(meta["name"])}<br>from basics to advanced</h1>'
        f'<p class="lead">{heading(meta["description"])}</p><a class="button" href="lesson-01.html">Start lesson one</a></section>'
        f'<section><h2>Set up your environment</h2><p>{inline(meta["setup"])}</p>{pre(meta["start"])}</section>'
        f'<section id="curriculum"><h2>Curriculum</h2><p>{len(lessons)} lessons · {len(practice)} worked problems · One capstone</p>'
        '<label for="course-search">Search lessons</label><input id="course-search" type="search" placeholder="Search by topic">'
        '<p id="search-status" aria-live="polite"></p>'
    )
    curriculum = "".join(cards)
    for stage in stage_names:
        curriculum = curriculum.replace(f"<h3>{stage}</h3>", f'</ol><h3>{stage}</h3><ol class="grid">')
    curriculum = curriculum.removeprefix("</ol>") + "</ol>"
    study_guides = (
        '<section aria-labelledby="study-guides"><h2 id="study-guides">Study guides</h2>'
        '<p><a href="linear-data-structures.html">Linear data structures in Python</a>'
        ' with node diagrams, runnable implementations, and worked problems.</p></section>'
    )
    home = header + curriculum + "</section>" + study_guides + f'<p><a href="{meta["reference"]}">Official language reference</a></p>'
    write(DOCS / "index.html", page("Course", home, meta, sidebar(lessons, None)), check)
    write(DOCS / ".nojekyll", "", check)
    questions = ["# Logic-building practice\n", "Trace each case by hand, write your own code, then compare with the [worked answers](solutions.md)."]
    answers = ["# Worked answers\n", "Each solution includes its reasoning and executable code. Run the suite from the repository root using " + chr(96) + "python tools/check.py" + chr(96) + "."]
    practice_page = ['<h1>Logic-building practice</h1><p class="lead">Write a contract, trace the examples, and test a boundary case before opening the solution.</p>']
    solution_file = ROOT / meta["solution"]
    solution_source = solution_file.read_text(encoding="utf-8")
    for number, item in enumerate(practice, 1):
        exercise_id = f"P{number:02}"
        anchor = exercise_id.lower()
        marker = re.search(rf"^(?://|#) {exercise_id}$", solution_source, re.M)
        assert marker, f"No solution marker for {exercise_id}"
        next_marker = re.search(r"^(?://|#) (?:P\d{2}|TESTS)$", solution_source[marker.end():], re.M)
        snippet_end = marker.end() + next_marker.start() if next_marker else len(solution_source)
        snippet = solution_source[marker.end():snippet_end].strip()
        line = solution_source.count("\n", 0, marker.start()) + 1
        questions.extend([f"## {exercise_id}", f"**{item['title']}.** {item['question']}", f"Test cases: {item['cases']}", f"<details><summary>Hint</summary>\n\n{item['hint']}\n\n</details>"])
        answers.extend([f"## {exercise_id}", f"**{item['title']}.** {item['answer']}", item["cost"],
                        fence(snippet, lang), f"[Open full solution file](../{meta['solution']}#L{line}) · [Question](questions.md#{anchor})"])
        practice_page.append(
            f'<article class="problem" id="{anchor}"><h2>{exercise_id} · {heading(item["title"])}</h2><p>{inline(item["question"])}</p>'
            f'<p><strong>Test cases</strong> {inline(item["cases"])}</p>'
            f'<details><summary>Show hint</summary><p>{inline(item["hint"])}</p></details>'
            f'<details><summary>Show worked solution</summary><p>{inline(item["answer"])}</p>'
            f'<p>{inline(item["cost"])}</p>{pre(snippet)}'
            f'<p><a href="{meta["repo"]}/blob/main/{meta["solution"]}#L{line}">Open full solution file</a></p></details></article>'
        )
    write(ROOT / "practice/questions.md", "\n\n".join(questions) + "\n", check)
    write(ROOT / "practice/solutions.md", "\n\n".join(answers) + "\n", check)
    write(DOCS / "practice.html", page("Practice", "".join(practice_page), meta, sidebar(lessons, None)), check)

    project_source = (ROOT / project["file"]).read_text(encoding="utf-8")
    project_sections = ["## Build and run", fence(project["run"], "sh"), "## Example result", fence(project["out"])]
    for entry in project["sections"]:
        project_sections.extend([f"## {entry[0]}", *entry[1:]])
    md_project = [f"# Capstone · {project['title']}\n", project["summary"], f"[Full project source]({Path(project['file']).name})", *project_sections]
    write(ROOT / "project/README.md", "\n\n".join(md_project) + "\n", check)
    project_html = (
        f'<p class="eyebrow">Capstone</p><h1>{heading(project["title"])}</h1><p class="lead">{inline(project["summary"])}</p>'
        f'<h2>Build and run</h2>{pre(project["run"])}<h2>Example result</h2>{pre(project["out"])}'
    )
    for entry in project["sections"]:
        project_html += f'<h2>{heading(entry[0])}</h2>' + "".join(f'<p>{inline(paragraph)}</p>' for paragraph in entry[1:])
    project_html += f'<details><summary>Read the complete source</summary>{pre(project_source)}</details><p><a href="{meta["repo"]}/tree/main/project">Open the project on GitHub</a></p>'
    write(DOCS / "project.html", page(project["title"], project_html, meta, sidebar(lessons, None)), check)
    linear_content = ROOT / "content/linear-structures"
    guide = load(linear_content / "guide.json")
    chapters = [chapter for file in sorted(linear_content.glob("chapters-*.json")) for chapter in load(file)]
    source = (ROOT / LINEAR_SOURCE).read_text(encoding="utf-8")
    guide_markdown, guide_html = render_linear_guide(guide, chapters, source, meta["repo"], inline, pre, fence)
    write(ROOT / "lessons/linear-data-structures.md", guide_markdown, check)
    write(DOCS / "linear-data-structures.html",
          page(guide["title"], guide_html, meta, sidebar(lessons, None), "assets/linear-guide.css"), check)
    print(f"{meta['name']}: {len(lessons)} lessons, {len(practice)} exercises, and one study guide.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = ROOT / "content"
    lessons = [lesson for file in sorted(content.glob("lessons-*.json")) for lesson in load(file)]
    build(load(content / "course.json"), lessons, load(content / "practice.json"), load(content / "project.json"), args.check)
