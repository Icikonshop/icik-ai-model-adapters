import unittest
from adapters import FixtureAdapter, TemplateAdapter, ContractError, invoke

class AdapterTests(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(invoke(FixtureAdapter(), "greeting")["text"], "Hello from a fictional adapter.")
    def test_template(self):
        self.assertEqual(invoke(TemplateAdapter(), "status")["text"], "Fictional template: status.")
    def test_unknown_input(self):
        with self.assertRaises(ContractError):
            invoke(FixtureAdapter(), "arbitrary prompt")
    def test_input_rejected_before_provider(self):
        class Never:
            def describe(self): raise AssertionError("Unexpected call")
        with self.assertRaises(ContractError):
            invoke(Never(), "not a scenario")
    def test_invalid_type(self):
        with self.assertRaises(ContractError):
            invoke(FixtureAdapter(), [])
    def test_production_mode(self):
        class Bad(FixtureAdapter):
            def describe(self): return {**super().describe(), "mode": "production"}
        with self.assertRaises(ContractError):
            invoke(Bad(), "greeting")
    def test_wrong_version(self):
        class Bad(FixtureAdapter):
            def describe(self): return {**super().describe(), "version": "2.0.0"}
        with self.assertRaises(ContractError):
            invoke(Bad(), "greeting")
    def test_inconsistent_response(self):
        class Bad(FixtureAdapter):
            def respond(self, scenario): return {**super().respond(scenario), "text": "other text"}
        with self.assertRaises(ContractError):
            invoke(Bad(), "status")
    def test_determinism(self):
        self.assertEqual(invoke(FixtureAdapter(), "status"), invoke(FixtureAdapter(), "status"))
if __name__ == "__main__":
    unittest.main()
