import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.hash_table.hash_map import HashTable  # noqa: E402


class HashMapTest(unittest.TestCase):

    def test_size_validation(self):
        for invalid_size in (0, -1, -10, True, False, 2.5, '4'):
            with self.assertRaises(ValueError):
                HashTable(invalid_size)

    def test_key_type_validation_rejects_bool_and_format_strings(self):
        table = HashTable(4)
        for bad_key in (True, False, '%s', '%d %d', 1.5, None):
            with self.assertRaises(TypeError):
                table.set(bad_key, 'v')
            with self.assertRaises(TypeError):
                table.get(bad_key)
            with self.assertRaises(TypeError):
                table.remove(bad_key)

    def test_chaining_collisions_updates_negative_keys_and_remove(self):
        table = HashTable(4)
        table.set(1, 'one')
        table.set(5, 'five')
        table.set(-3, 'neg_three')
        table.set(0, 'zero')
        self.assertEqual(table.get(1), 'one')
        self.assertEqual(table.get(5), 'five')
        self.assertEqual(table.get(-3), 'neg_three')
        self.assertEqual(table.get(0), 'zero')

        # Update existing key in collision chain without duplicating.
        table.set(5, 'FIVE')
        self.assertEqual(table.get(5), 'FIVE')
        self.assertEqual(len(table.table[1]), 3)

        table.remove(5)
        with self.assertRaises(KeyError):
            table.get(5)
        with self.assertRaises(KeyError):
            table.remove(5)
        self.assertEqual(table.get(1), 'one')
        self.assertEqual(table.get(-3), 'neg_three')

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'hash_map.py').read_text(encoding='utf-8')
        nb_raw = (here / 'hash_map.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile hash_map.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'hash_map.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
