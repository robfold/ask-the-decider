from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "ask-the-decider"
SKILL = SKILL_DIR / "SKILL.md"
SKILL_KO = SKILL_DIR / "SKILL.ko.md"
REFS = SKILL_DIR / "references"
SOURCES = REFS / "sources.md"
SOURCES_KO = REFS / "sources.ko.md"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKET = ROOT / ".claude-plugin" / "marketplace.json"


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text, level):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    return [l for l in body.splitlines() if l.startswith("#" * level + " ")]


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return match.group(1) if match else None


class AskTheDeciderSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable_and_user_invoked(self):
        """Given the skill metadata, when Claude reads the description, then it can distinguish a direct question from a questionnaire."""
        meta = frontmatter(read(SKILL))
        self.assertIsNotNone(meta)
        self.assertRegex(meta, r"(?m)^name: ask-the-decider$")
        self.assertRegex(meta, r"(?m)^disable-model-invocation: true$")
        description = re.search(r"(?m)^description: (.+)$", meta).group(1)
        self.assertIn("Use when", description)
        self.assertIn("Korean triggers", description)
        self.assertIn("ask them directly", description)
        self.assertNotIn(": ", description)
        self.assertNotIn("TODO", read(SKILL))

    def test_house_shape(self):
        text = read(SKILL)
        self.assertIn("fail in three ways:", text)
        self.assertEqual(
            [h.strip() for h in headings(text, 2)],
            ["## Steps", "## Rules that hold at every size", "## Sources"],
        )
        self.assertEqual(len(headings(text, 3)), 6)

    def test_steps_carry_the_method(self):
        text = read(SKILL)
        for phrase in (
            "### 1. Name the recipient",
            "### 2. Name the return",
            "### 3. Find the gap",
            "### 4. Draft the questionnaire",
            "### 5. Check it and read it back",
            "### 6. Close the loop",
            "**affected**",
            "**expertise**",
            "what the answers are for",
            "Drop every question the user or you could answer",
            "questionnaire-<slug>.md",
            "**settled**",
            "**assumed**",
            "**open**",
        ):
            self.assertIn(phrase, text)

    def test_rules_hold_the_guardrails(self):
        text = read(SKILL)
        for phrase in (
            "**Ask the user about the send, never the subject.**",
            "**Every question stands alone.**",
            "**One idea per question.**",
            "**Ask for the reason, not just the pick.**",
            "**Advice, not permission.**",
            "**Draft only.**",
        ):
            self.assertIn(phrase, text)

    def test_references_hold_the_detail(self):
        framing = read(REFS / "framing.md")
        for phrase in ("## The recipient", "## The return", "## The frame", "**Settled:**", "**Open:**", "**Outside:**", "time frame"):
            self.assertIn(phrase, framing)
        questions = read(REFS / "questions.md")
        for phrase in ("Ask why", "Do not pre-cut the options", "Is there an option we have not listed?", "## Live meeting mode", "Must answer today", "| Weak | Better | Why |"):
            self.assertIn(phrase, questions)
        template = read(REFS / "template.md")
        for phrase in ("Decision riding on this", "Reply by", "## Context", "**Outside this decision:**", "**Time frame:**", "> Why:", "> Answer:", "Anything we did not ask?"):
            self.assertIn(phrase, template)
        after = read(REFS / "after.md")
        for phrase in ("## Record", "## Decide", "## Close the loop", "word for word"):
            self.assertIn(phrase, after)

    def test_ui_metadata_is_explicit_only(self):
        text = read(OPENAI_YAML)
        self.assertIn('display_name: "Ask the Decider"', text)
        self.assertIn("$ask-the-decider", text)
        self.assertIn("allow_implicit_invocation: false", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(len(re.findall(r"\S+", read(SKILL))), 900)


class KoreanTextTest(unittest.TestCase):
    def test_skill_ko_mirrors_skill(self):
        english, korean = read(SKILL), read(SKILL_KO)
        self.assertIsNone(frontmatter(korean))
        self.assertTrue(korean.startswith("# Ask the Decider (한국어)"))
        self.assertIn("[SKILL.md](SKILL.md)", korean)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)

    def test_sources_ko_mirrors_sources(self):
        english, korean = read(SOURCES), read(SOURCES_KO)
        self.assertEqual(len(headings(english, 2)), len(headings(korean, 2)))


class SourcesTest(unittest.TestCase):
    def test_reading_and_upstream_are_named(self):
        text = read(SOURCES)
        reading = text.split("## Reading", 1)[1].split("## Upstream", 1)[0]
        self.assertIn("Facilitating Software Architecture", reading)
        self.assertIn("Chapter 4", reading)
        self.assertIn("Chapter 12", reading)
        self.assertIn("the author does not make that claim", reading)
        upstream = text.split("## Upstream", 1)[1].split("## Related skills", 1)[0]
        self.assertIn("mattpocock/skills", upstream)

    def test_practice_separates_events_from_advance_rules(self):
        practice = read(SOURCES).split("## Practice", 1)[1].split("## Reading", 1)[0]
        self.assertIn("| Rule | What happened |", practice)
        self.assertIn("| Rule | Reason |", practice)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, PLUGIN, MARKET, SKILL_KO, SOURCES_KO):
            self.assertTrue(path.is_file(), path)

    def test_relative_links_resolve(self):
        files = [SKILL, SKILL_KO, README, README_KO, *REFS.glob("*.md")]
        for path in files:
            for target in re.findall(r"\]\(([^)\s]+)\)", read(path)):
                if re.match(r"(https?:|mailto:|#)", target):
                    continue
                resolved = (path.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(resolved.exists(), f"{path.name}: {target}")

    def test_plugin_manifests(self):
        plugin = json.loads(read(PLUGIN))
        market = json.loads(read(MARKET))
        self.assertEqual(plugin["name"], "ask-the-decider")
        self.assertEqual(plugin["version"], "0.3.0")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/ask-the-decider")
        self.assertEqual(market["name"], "ask-the-decider")
        self.assertEqual(market["plugins"][0]["name"], "ask-the-decider")
        self.assertEqual(market["plugins"][0]["source"], "./")

    def test_readmes_share_the_promise_and_install_paths(self):
        english, korean = read(README), read(README_KO)
        self.assertIn("decision you cannot make alone", english)
        self.assertIn("혼자 내릴 수 없는 결정", korean)
        for text in (english, korean):
            self.assertIn("/plugin marketplace add robfold/ask-the-decider", text)
            self.assertIn("/plugin install ask-the-decider@ask-the-decider", text)
            self.assertIn("npx skills add robfold/ask-the-decider", text)
            self.assertIn("SKILL.ko.md", text)
            self.assertIn("$ask-the-decider", text)
            self.assertIn("mattpocock/skills", text)

    def test_old_names_stay_out(self):
        old_names = ("to-questionnaire", "decision-questionnaire", "grill-plan", "shared-language")
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "tests" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            if path.name.startswith("sources"):
                text = re.sub(r"## Upstream.*?(?=\n## |\Z)", "", text, flags=re.S)
            for old in old_names:
                for pattern in ("$" + old, "skills/" + old, "robfold/" + old, "name: " + old, old + "@"):
                    self.assertNotIn(pattern, text, f"{path.relative_to(ROOT)}: {pattern}")

    def test_license_is_mit_and_rob_owned(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
