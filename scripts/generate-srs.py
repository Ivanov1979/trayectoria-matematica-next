from pathlib import Path
from collections import Counter
import re
import hashlib

ROOT = Path(__file__).resolve().parents[1]

BACKLOG = ROOT / "docs" / "backlog"
REQUIREMENTS = ROOT / "docs" / "requirements"

SRS = REQUIREMENTS / "srs-foundation.md"

DRAFT = REQUIREMENTS / "software-requirements-specification.generated-v5.md"

REPORT = REQUIREMENTS / "srs-generation-report-v5.md"

EPICS = {
    1: "System Architecture",
    2: "Authentication and Authorization",
    3: "Curricular Architecture",
    4: "Teacher Interface",
    5: "Student Interface",
    6: "Course Management",
    7: "Interactive Mathematical Resources",
    8: "Learning Activity Engine",
    9: "Practicar para aprender",
    10: "Assessment Management",
    11: "Assessment Correction",
    12: "Learning Analytics",
    13: "Pedagogical AI",
    14: "Personalized Reinforcement",
    15: "Software Quality and Testing",
    16: "Deployment and Maintenance",
}

EXPECTED_COUNTS = [
    6, 8, 6, 5, 6, 7, 16, 9,
    7, 12, 7, 10, 7, 5, 8, 7
]


def read_document(path):
    return path.read_text(encoding="utf-8")


def parse_sections(content):
    sections = {}
    current = None

    for line in content.splitlines():
        match = re.match(r"^## (.+)$", line)

        if match:
            current = match.group(1).strip()

            if current in sections:
                raise ValueError(
                    f"Duplicate section: {current}"
                )

            sections[current] = []

        elif current is not None:
            sections[current].append(line)

    return {
        name: "\n".join(lines).strip()
        for name, lines in sections.items()
    }


def count_checkboxes(content):
    return len(
        re.findall(
            r"^\s*-\s*\[[ xX]\]",
            content,
            re.MULTILINE
        )
    )



def collect_sections(sections, prefixes):
    return "\n".join(
        body
        for heading, body in sections.items()
        if heading.casefold().startswith(prefixes)
    )


def acceptance_content(sections):
    return collect_sections(
        sections,
        ("acceptance criteria",)
    )


def test_content(sections):
    return collect_sections(
        sections,
        (
            "test cases",
            "acceptance criteria and",
            "resource-specific test scenarios",
        )
    )


def extract_test_ids(content, story_id):
    pattern = (
        r"\b(?:US-\d{2}\.\d{2}-TC-[A-Z0-9-]+"
        r"|TC-(?:US-)?\d{2}\.\d{2}-\d+"
        r"|TC-[A-Z0-9]+(?:-[A-Z0-9]+)*)\b"
    )

    identifiers = []

    for identifier in re.findall(pattern, content):
        if re.match(r"^(US-\d|TC-(?:US-)?\d{2}\.)", identifier):
            identifiers.append(identifier)
        else:
            identifiers.append(f"{story_id}:{identifier}")

    return identifiers


def count_acceptance_criteria(content):
    explicit = set(re.findall(
        r"\bAC-\d+\b", content
    ))
    return count_checkboxes(content) + len(explicit)


def extract_dependencies(content):
    return sorted(set(re.findall(
        r"\b(?:US-\d{2}\.\d{2}|EP-\d{2})\b",
        content
    )))


def extract_titles(content):
    titles = {}

    for line in content.splitlines():
        match = re.search(
            r"(US-\d{2}\.\d{2})\s*[—–-]\s*(.+)",
            line
        )

        if match:
            titles[match.group(1)] = match.group(2).strip()

    return titles


def source_link(path):
    return "../" + path.relative_to(
        ROOT / "docs"
    ).as_posix()



def normalize_headings(content, offset):
    """Adjust nested Markdown headings outside fenced code."""

    output = []
    fence = None

    for line in content.splitlines():

        marker = re.match(
            r"^ {0,3}(`{3,}|~{3,})(.*)$",
            line
        )

        if marker:
            token = marker.group(1)
            remainder = marker.group(2)

            if fence is None:
                fence = token

            elif (
                token[0] == fence[0]
                and len(token) >= len(fence)
                and not remainder.strip()
            ):
                fence = None

            output.append(line)
            continue

        if fence is not None:
            output.append(line)
            continue

        heading = re.match(
            r"^ {0,3}(#{1,6})\s+(.+)$",
            line
        )

        if heading:
            level = len(heading.group(1)) + offset
            title = heading.group(2).strip()

            if level <= 6:
                output.append(
                    "#" * level + " " + title
                )
            else:
                output.extend([
                    "",
                    f"**{title}**",
                    ""
                ])

        else:
            output.append(line)

    return "\n".join(output)


def generate_story(path, title, section_number):
    story_id = path.stem
    content = read_document(path)
    sections = parse_sections(content)

    output = [
        f"#### {section_number} {title}",
        "",
        f"**User Story:** {story_id}",
        "",
        f"**Source:** [{story_id}]({source_link(path)})",
        "",
        "**Status:** Generated draft — review required.",
        "",
    ]

    # Preserve every original section.
    for heading, body in sections.items():
        output.extend([
            f"##### {heading}",
            "",
            normalize_headings(body, 3),
            "",
        ])

    output.extend([
        "##### Requirements Status",
        "",
        "These requirements are derived from the "
        "existing Product Backlog.",
        "",
        "Detailed refinement, implementation, "
        "verification, and validation remain pending.",
        "",
        "---",
        "",
    ])

    stats = {
        "story": story_id,
        "ac": count_acceptance_criteria(
            acceptance_content(sections)
        ),
        "tasks": count_checkboxes(
            sections.get("Technical Tasks", "")
        ),
        "tests": len(set(extract_test_ids(
            test_content(sections), story_id
        ))),
        "dod": count_checkboxes(
            sections.get("Definition of Done", "")
        ),
    }

    return "\n".join(output), stats


def main():
    print("Trayectoria Matemática — SRS Generator")
    print("=" * 50)

    original_bytes = SRS.read_bytes()
    original = original_bytes.decode("utf-8")

    original_hash = hashlib.sha256(
        original_bytes
    ).hexdigest()

    if "#### 7.2.8 Requirements Traceability" not in original:
        raise ValueError("EP-01 baseline is incomplete.")

    if re.search(r"^### 7\.3\b", original, re.MULTILINE):
        raise ValueError("EP-02 already exists in the SRS.")

    if re.search(r"^## 8\.", original, re.MULTILINE):
        raise ValueError(
            "Section 8 already exists. Manual integration required."
        )

    documents = list(BACKLOG.rglob("*.md"))

    if len(documents) != 142:
        raise ValueError(
            f"Expected 142 documents, found {len(documents)}."
        )

    known_ids = {
        path.stem
        for path in documents
        if path.stem.startswith("US-")
    }

    known_ids.update(
        f"EP-{number:02d}" for number in EPICS
    )

    warnings = []
    test_ids = []
    story_ids = []
    all_stats = []
    generated = []
    traceability = []

    for number, epic_title in EPICS.items():
        epic_id = f"EP-{number:02d}"
        epic_folder = BACKLOG / epic_id
        epic_path = epic_folder / "epic.md"

        epic_content = read_document(epic_path)
        epic_sections = parse_sections(epic_content)
        titles = extract_titles(epic_content)

        stories = sorted(epic_folder.glob("US-*.md"))

        if len(stories) != EXPECTED_COUNTS[number - 1]:
            raise ValueError(
                f"Unexpected story count in {epic_id}."
            )

        section = f"7.{number + 1}"

        if number > 1:
            generated.extend([
                f"### {section} {epic_title}",
                "",
                f"**Epic:** {epic_id}",
                "",
                f"**Source:** [{epic_id}]"
                f"({source_link(epic_path)})",
                "",
            ])

            for heading, body in epic_sections.items():
                generated.extend([
                    f"#### {heading}",
                    "",
                    normalize_headings(body, 2),
                    "",
                ])

        for index, path in enumerate(stories, start=1):
            story_id = path.stem
            story_ids.append(story_id)

            expected_id = f"US-{number:02d}.{index:02d}"

            if story_id != expected_id:
                raise ValueError(
                    f"Expected {expected_id}, found {story_id}."
                )

            content = read_document(path)
            sections = parse_sections(content)

            if story_id not in titles:
                warnings.append(
                    f"{story_id}: title missing from Epic."
                )

            if not acceptance_content(sections):
                warnings.append(
                    f"{story_id}: missing Acceptance Criteria section."
                )
            elif not count_acceptance_criteria(
                acceptance_content(sections)
            ):
                warnings.append(
                    f"{story_id}: explicit Acceptance Criteria "
                    "require refinement."
                )

            if not extract_test_ids(
                test_content(sections), story_id
            ):
                warnings.append(
                    f"{story_id}: missing identifiable Test Cases."
                )

            if not sections.get("Definition of Done"):
                warnings.append(
                    f"{story_id}: missing Definition of Done."
                )

            dependencies = extract_dependencies(
                sections.get("Dependencies", "")
            )

            for dependency in dependencies:
                if dependency not in known_ids:
                    warnings.append(
                        f"{story_id}: unknown dependency "
                        f"{dependency}."
                    )

                if dependency == story_id:
                    warnings.append(
                        f"{story_id}: self-dependency."
                    )

            test_ids.extend(extract_test_ids(
                test_content(sections), story_id
            ))

            subsection = f"{section}.{index}"

            title = titles.get(story_id, story_id)

            text, stats = generate_story(
                path,
                title,
                subsection
            )

            all_stats.append(stats)

            traceability.append(
                f"| {epic_id} | {story_id} | "
                f"{subsection} | {stats['tests']} |"
            )

            # Preserve the manually documented EP-01.
            if number > 1:
                generated.append(text)

        print(
            f"{epic_id}: {len(stories)} stories processed"
        )

    if len(story_ids) != 126:
        raise ValueError("Expected 126 User Stories.")

    if len(set(story_ids)) != 126:
        raise ValueError("Duplicate User Story identifiers.")

    duplicates = [
        test_id
        for test_id, count in Counter(test_ids).items()
        if count > 1
    ]

    for test_id in duplicates:
        warnings.append(
            f"Duplicate Test Case identifier: {test_id}"
        )

    totals = {
        key: sum(item[key] for item in all_stats)
        for key in ["ac", "tasks", "tests", "dod"]
    }

    report = [
        "# SRS Generation Report",
        "",
        "## Generation Summary",
        "",
        "| Metric | Count |",
        "|---|---:|",
        f"| Epics | {len(EPICS)} |",
        f"| User Stories | {len(story_ids)} |",
        "| Preserved User Stories | 6 |",
        "| Generated User Stories | 120 |",
        f"| Identified Acceptance Criteria | {totals['ac']} |",
        f"| Technical Task checkboxes | {totals['tasks']} |",
        f"| Identified Test Cases | {totals['tests']} |",
        f"| Definition of Done checkboxes | {totals['dod']} |",
        f"| Warnings | {len(warnings)} |",
        "",
        "## Source Baseline",
        "",
        f"SHA-256: `{original_hash}`",
        "",
        "## Requirements Traceability",
        "",
        "| Epic | User Story | SRS Subsection | Test Cases |",
        "|---|---|---|---:|",
        *traceability,
        "",
        "## Validation Warnings",
        "",
    ]

    report.extend(
        [f"- {warning}" for warning in warnings]
        if warnings else ["- No structural warnings detected."]
    )

    report.extend([
        "",
        "## Limitations",
        "",
        "- Generated requirements require human review.",
        "- Acceptance Criterion counts depend on explicit IDs or checkboxes.",
        "- Test execution and coverage are not established.",
        "- Full dependency cycle analysis remains pending.",
        "- Mathematical and pedagogical correctness "
        "require validation.",
        "",
    ])

    draft_content = (
        original
        + "\n\n"
        + "\n".join(generated)
        + "\n"
    )

    if not draft_content.startswith(original):
        raise ValueError("Original SRS was not preserved.")

    if SRS.read_bytes() != original_bytes:
        raise ValueError("Source SRS changed during generation.")

    # Never overwrite existing files.
    for path in [DRAFT, REPORT]:
        if path.exists():
            raise FileExistsError(
                f"Output already exists: {path.name}"
            )

    with DRAFT.open("x", encoding="utf-8", newline="") as file:
        file.write(draft_content)

    with REPORT.open("x", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("=" * 50)
    print("Generation completed.")
    print(f"Epics: {len(EPICS)}")
    print(f"User Stories: {len(story_ids)}")
    print("Preserved User Stories: 6")
    print("Generated User Stories: 120")
    print(f"Acceptance Criteria: {totals['ac']}")
    print(f"Technical Tasks: {totals['tasks']}")
    print(f"Test Cases: {totals['tests']}")
    print(f"Warnings: {len(warnings)}")
    print(f"Draft: {DRAFT.relative_to(ROOT)}")
    print(f"Report: {REPORT.relative_to(ROOT)}")
    print("Original SRS preserved.")


if __name__ == "__main__":
    main()