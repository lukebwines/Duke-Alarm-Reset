import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "custom_components" / "duke_alarm_reset"
spec = importlib.util.spec_from_file_location("observation_model", ROOT / "model.py")
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


class TestObservation(unittest.TestCase):
    def test_alarm_preserved(self):
        self.assertEqual(model.observed_value("A05 allarme pressostato"), "A05 allarme pressostato")
    def test_ok_preserved(self):
        self.assertEqual(model.observed_value("OK"), "OK")
    def test_unknown(self):
        self.assertIsNone(model.observed_value("unknown"))
    def test_unavailable(self):
        self.assertIsNone(model.observed_value("unavailable"))
    def test_missing(self):
        self.assertIsNone(model.observed_value(None))
    def test_empty(self):
        self.assertIsNone(model.observed_value(""))
    def test_numeric_zero_not_inferred(self):
        self.assertEqual(model.observed_value("0"), "0")
    def test_manifest(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        self.assertEqual(manifest["version"], "0.2.0")
        self.assertTrue(manifest["config_flow"])
    def test_python_syntax(self):
        for path in ROOT.glob("*.py"):
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
    def test_translation_keys(self):
        base = json.loads((ROOT / "strings.json").read_text())["config"]
        for lang in ("it", "en"):
            translated = json.loads((ROOT / "translations" / f"{lang}.json").read_text())["config"]
            self.assertEqual(set(base["error"]), set(translated["error"]))
            self.assertEqual(set(base["step"]["user"]["data"]), set(translated["step"]["user"]["data"]))
