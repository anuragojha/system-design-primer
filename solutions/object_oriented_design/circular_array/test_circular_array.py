import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.circular_array.circular_array import (  # noqa: E402
    CircularArray,
)


class CircularArrayTest(unittest.TestCase):

    def test_empty_array_behavior_and_type_validation(self):
        empty = CircularArray()
        self.assertEqual(len(empty), 0)
        self.assertEqual(list(empty), [])
        self.assertEqual(empty[:], [])
        self.assertEqual(empty[1:5], [])
        empty.rotate(3)
        self.assertEqual(repr(empty), 'CircularArray([])')

        with self.assertRaises(IndexError):
            _ = empty[0]
        for bad_shift in (True, False, 1.5, '1', None):
            with self.assertRaises(TypeError):
                empty.rotate(bad_shift)

    def test_rotation_negative_indexing_and_slicing(self):
        ca = CircularArray(['a', 'b', 'c', 'd', 'e'])
        ca.rotate(2)  # Logical order: ['d', 'e', 'a', 'b', 'c']
        self.assertEqual(list(ca), ['d', 'e', 'a', 'b', 'c'])
        self.assertEqual(ca[0], 'd')
        self.assertEqual(ca[-1], 'c')
        self.assertEqual(ca[-5], 'd')

        with self.assertRaises(IndexError):
            _ = ca[5]
        with self.assertRaises(IndexError):
            _ = ca[-6]
        with self.assertRaises(TypeError):
            _ = ca[True]
        with self.assertRaises(TypeError):
            ca.rotate(True)

        # Slice reads across wraparound boundary
        self.assertEqual(ca[1:4], ['e', 'a', 'b'])
        self.assertEqual(ca[::2], ['d', 'a', 'c'])
        self.assertEqual(ca[::-1], ['c', 'b', 'a', 'e', 'd'])
        self.assertEqual(ca[-4:-1], ['e', 'a', 'b'])

        # Item and slice assignment
        ca[0] = 'D'
        self.assertEqual(ca[0], 'D')
        ca[1:3] = ['E', 'A', 'X']
        self.assertEqual(list(ca), ['D', 'E', 'A', 'X', 'b', 'c'])

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'circular_array.py').read_text(encoding='utf-8')
        nb_raw = (here / 'circular_array.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile circular_array.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'circular_array.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
