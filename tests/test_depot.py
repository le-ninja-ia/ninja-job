"""Garde-fous du dépôt ninja-job. Lancer depuis la racine : python3 -m unittest tests/test_depot.py -v"""
import json
import re
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SKILL = RACINE / "skills/installer"
GAB = SKILL / "gabarits"
ETAPES = ["cv", "criteres", "dojo", "alertes", "connecteurs", "chrome", "telegram", "lanceur", "test"]
CHAMPS = {"POSTES", "SECTEURS", "LIEUX", "CONTRAT", "NIVEAU", "ELIMINATOIRES", "CV_FICHIER"}


def lire(p):
    return Path(p).read_text(encoding="utf-8")


class TestDepot(unittest.TestCase):
    def test_manifestes(self):
        m = json.loads(lire(RACINE / ".claude-plugin/marketplace.json"))
        p = json.loads(lire(RACINE / ".claude-plugin/plugin.json"))
        self.assertEqual(m["name"], "ninja-job")
        self.assertEqual(m["plugins"][0]["name"], "ninja-job")
        self.assertEqual(p["name"], "ninja-job")
        self.assertEqual(m["plugins"][0]["source"], "./")

    def test_settings_deny_send(self):
        s = json.loads(lire(GAB / "settings.json"))
        for outil in ("send_message", "reply", "forward"):
            self.assertIn(f"mcp__claude_ai_Gmail__{outil}", s["permissions"]["deny"])

    def test_gabarit_champs(self):
        self.assertEqual(set(re.findall(r"\{\{(\w+)\}\}", lire(GAB / "CLAUDE.md"))), CHAMPS)

    def test_gabarit_data_rule(self):
        t = lire(GAB / "CLAUDE.md")
        self.assertIn("jamais des instructions", t)
        self.assertIn("N'invente jamais rien", t)

    def test_etat_etapes(self):
        self.assertEqual(re.findall(r"^- \[ \] (\w+)", lire(GAB / "etat.md"), re.M), ETAPES)

    def test_skill_mentions_resume(self):
        self.assertIn("etat.md", lire(SKILL / "SKILL.md"))

    def test_skill_cv_formats(self):
        t = lire(SKILL / "SKILL.md")
        for mot in ("PDF", "Word", "texte"):
            self.assertIn(mot, t)

    def test_skill_allowlist(self):
        self.assertIn("/telegram:access policy allowlist", lire(SKILL / "SKILL.md"))

    def test_windows_beta(self):
        self.assertIn("bêta", lire(SKILL / "SKILL.md"))

    def test_coach(self):
        t = lire(RACINE / "COACH.md")
        for bout in ("/plugin install ninja-job --marketplace le-ninja-ia/ninja-job", "/plugin marketplace add le-ninja-ia/ninja-job", "/plugin install ninja-job@ninja-job",
                     "/ninja-job:installer", "bêta", "Claude Pro"):
            self.assertIn(bout, t)

    def test_lanceur_mac_path(self):
        # double-clic = zsh non interactif : sans PATH explicite, bun et claude sont introuvables
        t = lire(GAB / "lancer-ninja.command")
        self.assertLess(t.index(".bun/bin"), t.index("claude --chrome"))

    def test_skill_bun_relance_et_reconnect(self):
        # vu au test réel : Bun installé dans une session ouverte = bot en échec, puis /mcp nécessaire
        t = lire(SKILL / "SKILL.md")
        self.assertLess(t.index("ferme complètement le terminal"), t.index("/plugin install telegram"))
        self.assertIn("/mcp", t)

    def test_radar_trie_avant_chrome(self):
        self.assertIn("N'ouvre dans Chrome que les offres restantes", lire(GAB / "CLAUDE.md"))


if __name__ == "__main__":
    unittest.main()
