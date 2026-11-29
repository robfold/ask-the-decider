from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "to-questionnaire" / "SKILL.md"
TEMPLATE = ROOT / "skills" / "to-questionnaire" / "references" / "template.md"
OPENAI_YAML = ROOT / "skills" / "to-questionnaire" / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


class ToQuestionnaireSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable_and_user_invoked(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^name: to-questionnaire$")
        self.assertRegex(text, r"(?m)^description: Use when .+")
        self.assertRegex(text, r"(?m)^disable-model-invocation: true$")
        self.assertIn("Korean triggers", text)
        self.assertNotIn("TODO", text)

    def test_interview_targets_the_send_not_the_subject(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Recipient → Return → Gap → Draft → Check",
            "Ask the user only about the send",
            "Do not quiz the user about the subject",
            "Drop every question the user or you could answer",
            "questionnaire-<slug>.md",
        ):
            self.assertIn(phrase, text)

    def test_question_rules_are_explicit(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "One idea per question",
            "Most important first",
            "Stand alone",
            "what the user will do if it is chosen",
            "Don't know",
            "Live meeting mode",
            "Do not send the questionnaire",
        ):
            self.assertIn(phrase, text)

    def test_template_has_decision_context_and_options(self):
        text = TEMPLATE.read_text(encoding="utf-8")
        for phrase in (
            "Decision riding on this",
            "Reply by",
            "## Context",
            "## How to answer",
            "What this changes",
            "> Answer:",
            "Anything we did not ask?",
            "Must answer today",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_is_explicit_only(self):
        text = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "To Questionnaire"', text)
        self.assertIn("$to-questionnaire", text)
        self.assertIn("allow_implicit_invocation: false", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", SKILL.read_text(encoding="utf-8"))
        self.assertLessEqual(len(words), 700)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = README.read_text(encoding="utf-8")
        korean = README_KO.read_text(encoding="utf-8")
        self.assertIn("decision you cannot make alone", english)
        self.assertIn("혼자 내릴 수 없는 결정", korean)
        for text in (english, korean):
            self.assertIn("npx skills add robfold/decision-questionnaire", text)
            self.assertIn("https://github.com/robfold/decision-questionnaire.git", text)
            self.assertIn("skills/to-questionnaire", text)
            self.assertIn("$to-questionnaire", text)

    def test_sources_are_attributed(self):
        for text in (
            README.read_text(encoding="utf-8"),
            README_KO.read_text(encoding="utf-8"),
        ):
            self.assertIn("Matt Pocock", text)
            self.assertIn("mattpocock/skills", text)

    def test_license_is_mit_and_rob_owned(self):
        text = LICENSE.read_text(encoding="utf-8")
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
