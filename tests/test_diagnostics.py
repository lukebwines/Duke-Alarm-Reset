import json
import unittest
from duke_diagnostics import DUKE_MAP, inspect_diagnostics


def fixture():
    return {"integration_manifest": {"version": "2.9.2"}, "data": {"entry": {"data": {"password": "PRIVATE", "ble_bootstrap_devices": [{"name": "fixture", "mac": "PRIVATE", "product_serial": "PRIVATE", "id_registers_map": DUKE_MAP, "device_info": {"cod_art": "7020045"}, "register_map": {"alarms_get": {"enc_val": [{"lang": "ITA", "description": "A05 allarme pressostato"}]}}}]}}, "devices": {"fixture": {"alarms_get": {"reg_key_group": "alarms"}, "alarms_enable": {"reg_key_group": "alarms"}}}}}


class TestDiagnostics(unittest.TestCase):
    def test_recognizes_duke(self):
        self.assertTrue(inspect_diagnostics(fixture())["devices"][0]["map_recognized"])
    def test_alarm_count(self):
        self.assertEqual(inspect_diagnostics(fixture())["devices"][0]["alarm_register_count"], 2)
    def test_codes(self):
        self.assertEqual(inspect_diagnostics(fixture())["devices"][0]["alarm_codes"], ["A05"])
    def test_privacy(self):
        self.assertNotIn("PRIVATE", json.dumps(inspect_diagnostics(fixture())))
    def test_no_reset(self):
        self.assertFalse(inspect_diagnostics(fixture())["reset_implemented"])
    def test_unknown_map(self):
        doc = fixture(); doc["data"]["entry"]["data"]["ble_bootstrap_devices"][0]["id_registers_map"] = "OTHER"
        self.assertEqual(inspect_diagnostics(doc)["devices"], [])
    def test_missing_data(self):
        self.assertEqual(inspect_diagnostics({})["devices"], [])
    def test_version(self):
        self.assertEqual(inspect_diagnostics(fixture())["integration_version"], "2.9.2")

if __name__ == "__main__":
    unittest.main()
