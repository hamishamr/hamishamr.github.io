#!/usr/bin/env python3
"""Convert the HAMISH guide to editable Markdown, preserving equation numbering."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".local/source_material/user-guide/hamuser.tex"
WORK = SOURCE.parent
OUTPUT = ROOT / "_pages/user-guide"
ENV = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"), TMP=str(ROOT / ".local/tmp"),
           TEMP=str(ROOT / ".local/tmp"), TEXMFVAR=str(ROOT / ".local/texmf-var"),
           TEXMFCONFIG=str(ROOT / ".local/texmf-config"))

def run(command, **kwargs):
    return subprocess.run(command, check=True, text=True, capture_output=True,
                          env=ENV, **kwargs).stdout

def pandoc(text, reader="latex", writer="json"):
    return run(["pandoc", "-f", reader, "-t", writer, "--wrap=auto", "--columns=88"], input=text)

def raw(text, block=False):
    return {"t": "RawBlock" if block else "RawInline", "c": ["markdown", text]}

def url(slug):
    return "{{ '/documentation/user-guide/" + slug + "/' | relative_url }}"

def flatten(node):
    if isinstance(node, list):
        return "".join(flatten(item) for item in node)
    if not isinstance(node, dict):
        return ""
    if node.get("t") == "Str":
        return node["c"]
    if node.get("t") in ("Space", "SoftBreak", "LineBreak"):
        return " "
    return flatten(node.get("c", []))

# The source selects the dvips driver. Its AUX file provides the original
# equation numbers, which are checked below before any chapters are written.
for _ in range(2):
    log = run(["latex", "-interaction=nonstopmode", "-halt-on-error", SOURCE.name], cwd=WORK)
    (WORK / "build-output.txt").write_text(log)
source = re.sub(r"(?<!\\)%[^\n]*", "", SOURCE.read_text())
aux = (WORK / "hamuser.aux").read_text()
labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
citations = dict(re.findall(r"\\bibcite\{([^}]+)\}\{([^}]+)\}", aux))
bibliography = re.search(r"\\begin\{thebibliography\}\{99\}(.*?)\\end\{thebibliography\}",
                         source, re.S).group(1)
entries = re.findall(r"\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\Z)", bibliography, re.S)
source = source[:source.index(r"\begin{thebibliography}")]
source = source[source.index(r"\section{Introduction}"):]
sections = [s for s in re.split(r"(?=\\section\*?\{)", source) if s.strip()]
slugs = ["introduction", "mathematical-formulation", "spatial-discretisation",
         "fluxes-and-source-terms", "time-stepping", "stencil-generation",
         "running-the-code", "pre-processors", "acknowledgements"]
assert len(sections) == len(slugs)
equations, label_targets = {}, {}
counter = 0
environment_count = 0

def prepare_math(match, slug):
    global counter, environment_count
    environment_count += 1
    environment, body = match.group(1), match.group(2).strip()
    if environment == "equation":
        groups = [[body]]
    else:
        # Keep nonnumbered continuation rows with their numbered final row.
        groups, group = [], []
        for row in re.split(r"\\\\(?:\[[^\]]*\])?", body):
            if not row.strip():
                continue
            group.append(row.strip())
            if r"\nonumber" not in row:
                groups.append(group)
                group = []
        assert not group, "Unfinished multiline equation"
    rendered = []
    for rows in groups:
        counter += 1
        for label in re.findall(r"\\label\{([^}]+)\}", "\n".join(rows)):
            assert labels[label] == str(counter), (label, labels[label], counter)
            label_targets[label] = (slug, counter)
        clean = [re.sub(r"\\label\{[^}]+\}|\\nonumber", "", row).strip() for row in rows]
        if environment == "eqnarray":
            clean = [re.sub(r"&\s*([^&]+?)\s*&", r"&\1 ", row, count=1) for row in clean]
        tex = (r"\begin{aligned}" + "\n" + " \\\\\n".join(clean) +
               "\n" + r"\end{aligned}") if environment == "eqnarray" else clean[0]
        tex += "\n" + r"\tag{" + str(counter) + "}"
        # Adjacent TeX groups must not be read as a Liquid variable.
        tex = tex.replace("{{", "{ {")
        rendered.append("$$\n" + tex + "\n$$\n{: #equation-" + str(counter) + "}")
    marker = "HAMISHEQUATION" + str(environment_count)
    equations[marker] = "\n\n".join(rendered)
    return "\n\n" + marker + "\n\n"

for i, slug in enumerate(slugs):
    sections[i] = re.sub(r"\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}",
                         lambda m: prepare_math(m, slug), sections[i], flags=re.S)

# Read the horizontal table rows directly from the LaTeX source.
source_tables = re.findall(r"\\begin\{table\}.*?\\end\{table\}", source, re.S)
assert len(source_tables) == 4


def horizontal_source_table(number, caption, classes):
    tabular = re.search(r"\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}",
                        source_tables[number - 1], re.S)
    assert tabular, f"Table {number} has no tabular environment"
    rows = []
    for row in re.split(r"\\\\", tabular.group(1).replace(r"\hline", "")):
        if not row.strip():
            continue
        cells = []
        for cell in row.split("&"):
            cell = re.sub(r"\s+", " ", cell).strip()
            cell = re.sub(r"\{\\tt\s+([^{}]+)\}", r"`\1`", cell)
            cell = re.sub(r"\$([^$]+)\$", r"$$\1$$", cell)
            cells.append(cell)
        rows.append(cells)
    assert len(rows) == 2 and len(rows[0]) == len(rows[1])
    expected_columns = {2: 8, 3: 19}
    assert len(rows[0]) == expected_columns[number]
    lines = ["| " + " | ".join(rows[0]) + " |",
             "| " + " | ".join([":---:"] * len(rows[0])) + " |",
             "| " + " | ".join(rows[1]) + " |"]
    return (f"**Table {number}. {caption}**\n\n" + "\n".join(lines) +
            f"\n{{: #table-{number} {classes} }}")


tables = [
"""**Table 1. Example of a Morton code**

| Interleaved coordinate bits | Level bits |
| --- | --- |
| `010 001 001 011 010 000 010 001 001 011 010 000 001 001 011 010 000 000` | `000100` |""",
horizontal_source_table(
    2, "Structure of a branchpoint in the octree",
    ".table .table-bordered .table-sm .text-center .w-auto .mx-auto"),
horizontal_source_table(
    3, r"Monomials $$\psi_{k}$$ for a fourth-order reconstruction ($$p=3$$)",
    ".table .table-bordered .table-sm .text-center .d-block .table-responsive"),
"""**Table 4. Coefficients for the explicit TVB Runge–Kutta method**

| $$i$$ | $$c_i$$ | $$b_i$$ | $$\\hat{b}_i$$ |
| --- | --- | --- | --- |
| 1 | 0 | $$\\frac{1}{6}$$ | $$\\frac{3}{4}$$ |
| 2 | 1 | $$\\frac{1}{6}$$ | $$\\frac{3}{16}$$ |
| 3 | $$\\frac{1}{2}$$ | $$\\frac{2}{3}$$ | $$\\frac{3}{4}$$ |"""
]
table_counter = 0

def replace_table(match):
    global table_counter
    table_counter += 1
    return "\n\nHAMISHTABLE" + str(table_counter) + "\n\n"

sections = [re.sub(r"\\begin\{table\}.*?\\end\{table\}", replace_table, text, flags=re.S)
            for text in sections]
assert table_counter == 4

# Resolve section references separately from equation references.
section_targets = {}
for slug, text in zip(slugs, sections):
    ast = json.loads(pandoc(text))
    for block in ast["blocks"]:
        if block["t"] == "Header":
            identifier = block["c"][1][0]
            if identifier in labels:
                section_targets[identifier] = (slug, labels[identifier])

def transform(node):
    if isinstance(node, list):
        return [transform(item) for item in node]
    if not isinstance(node, dict):
        return node
    kind, value = node.get("t"), node.get("c")
    if kind == "Math":
        assert value[0]["t"] == "InlineMath", "Unconverted display equation"
        return raw("$$" + value[1].replace("{{", "{ {") + "$$")
    if kind == "Cite":
        links = []
        for citation in value[0]:
            number = citations[citation["citationId"]]
            links.append("[" + number + "](" + url("references") + "#reference-" + number + ")")
        return raw("[" + ", ".join(links) + "]")
    if kind == "Link":
        attributes = dict(value[0][2])
        if "reference" in attributes:
            reference = attributes["reference"]
            if reference in label_targets:
                slug, number = label_targets[reference]
                anchor = "equation-" + str(number)
            else:
                slug, number = section_targets[reference]
                anchor = reference
            return raw("[" + str(number) + "](" + url(slug) + "#" + anchor + ")")
    if kind == "RawInline" and value[0] == "latex":
        raise ValueError("Unconverted LaTeX: " + value[1])
    result = dict(node)
    if value is not None:
        result["c"] = transform(value)
    return result

def markdown(blocks, api_version):
    def clean(node):
        if isinstance(node, list):
            result = []
            for item in node:
                if isinstance(item, dict) and item.get("t") in ("Span", "Div"):
                    result.extend(clean(item["c"][1]))
                else:
                    result.append(clean(item))
            return result
        if isinstance(node, dict):
            return {k: clean(v) for k, v in node.items()}
        return node
    document = {"pandoc-api-version": api_version, "meta": {}, "blocks": clean(blocks)}
    return pandoc(json.dumps(document), "json",
                  "markdown+pipe_tables-raw_html-native_divs-native_spans-bracketed_spans")

OUTPUT.mkdir(exist_ok=True)
heading_count = 0
for chapter_index, (slug, text) in enumerate(zip(slugs, sections), 1):
    ast = json.loads(pandoc(text))
    blocks = transform(ast["blocks"])
    title = flatten(ast["blocks"][0]["c"][2]).strip()
    subnumber = subsubnumber = 0
    for i, block in enumerate(blocks):
        if block["t"] == "Header":
            heading_count += 1
            level, attr, inline = block["c"]
            heading = flatten(inline).strip()
            if chapter_index <= 8:
                if level == 1:
                    prefix = str(chapter_index)
                elif level == 2:
                    subnumber += 1
                    subsubnumber = 0
                    prefix = f"{chapter_index}.{subnumber}"
                else:
                    subsubnumber += 1
                    prefix = f"{chapter_index}.{subnumber}.{subsubnumber}"
                heading = prefix + ". " + heading
            blocks[i] = raw("#" * level + " " + heading + "\n{: #" + attr[0] + "}", True)
        elif block["t"] == "Para":
            marker = flatten(block["c"]).strip()
            if marker in equations:
                blocks[i] = raw(equations[marker], True)
            elif marker.startswith("HAMISHTABLE"):
                blocks[i] = raw(tables[int(marker.removeprefix("HAMISHTABLE")) - 1], True)
    body = markdown(blocks, ast["pandoc-api-version"])
    assert "HAMISHEQUATION" not in body and "HAMISHTABLE" not in body
    navigation = "[Guide contents]({{ '/documentation/' | relative_url }})"
    if chapter_index > 1:
        navigation += " · [Previous chapter](" + url(slugs[chapter_index - 2]) + ")"
    next_slug = slugs[chapter_index] if chapter_index < len(slugs) else "references"
    navigation += " · [Next chapter](" + url(next_slug) + ")"
    front = ("---\ntitle: " + json.dumps(title + " — HAMISH User Guide") +
             "\nlayout: page\npermalink: /documentation/user-guide/" + slug +
             "/\nmath: true\n# Converted from hamuser.tex; version 2.16, April 2026.\n---\n\n")
    toc = "\n\n* Contents\n{:toc}\n\n" if re.search(r"^## ", body, re.M) else "\n\n"
    first_heading = re.match(r"(# [^\n]+\n\{:[^\n]+\}\n)(.*)", body, re.S)
    assert first_heading
    first, rest = first_heading.group(1).rstrip(), first_heading.group(2).lstrip()
    # Keep links to the complete TeX-derived reconstruction sections after regeneration.
    overview = ("{% include reconstruction-schemes.md %}\n\n"
                if slug == "spatial-discretisation" else "")
    (OUTPUT / (slug + ".md")).write_text(
        front + navigation + "\n\n*HAMISH User Guide · Version 2.16 · April 2026*\n\n" +
        first + toc + overview + rest + "\n\n---\n\n" + navigation + "\n")

references = []
for key, entry in entries:
    ast = json.loads(pandoc(entry))
    text = markdown(transform(ast["blocks"]), ast["pandoc-api-version"]).strip()
    number = citations[key]
    references.append("**[" + number + "]** " + text + "\n{: #reference-" + number + "}")
(OUTPUT / "references.md").write_text(
    "---\ntitle: HAMISH User Guide references\nlayout: page\n"
    "permalink: /documentation/user-guide/references/\nmath: true\n---\n\n"
    "[Guide contents]({{ '/documentation/' | relative_url }})\n\n"
    "# References\n\n" + "\n\n".join(references) + "\n")
audit = {"chapters": len(sections), "headings": heading_count,
         "numbered_equations": counter, "equation_environments": environment_count,
         "tables": table_counter, "references": len(entries), "equation_labels": label_targets}
(ROOT / ".local/notes/user-guide-conversion.json").write_text(json.dumps(audit, indent=2) + "\n")
print(json.dumps({k: v for k, v in audit.items() if k != "equation_labels"}))
