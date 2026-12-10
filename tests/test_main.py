import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'contract': {'count': {'type': 'integer', 'required': True, 'enum': [1, 2]}}, 'arguments': {'count': True, 'extra': 1}}), {'valid': False, 'errors': [{'field': 'count', 'reason': 'wrong-type'}, {'field': 'extra', 'reason': 'unknown'}]})
    def test_valid_1(self):
        self.assertEqual(run({'contract': {'mode': {'type': 'string', 'required': True, 'enum': ['read']}}, 'arguments': {'mode': 'read'}}), {'valid': True, 'errors': []})
    def test_valid_2(self):
        self.assertEqual(run({'contract': {'mode': {'type': 'string', 'required': True, 'enum': []}}, 'arguments': {}}), {'valid': False, 'errors': [{'field': 'mode', 'reason': 'missing'}]})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'contract': {'x': {'type': 'number', 'required': True, 'enum': []}}, 'arguments': {}})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'contract': {'x': {'type': 'integer', 'required': True, 'enum': [True]}}, 'arguments': {}})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'contract': {}, 'arguments': []})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
