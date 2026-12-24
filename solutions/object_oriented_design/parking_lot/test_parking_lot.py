import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.parking_lot.parking_lot import (  # noqa: E402
    Bus,
    Car,
    Level,
    Motorcycle,
    ParkingLot,
    ParkingSpot,
    VehicleSize,
)


class ParkingLotTest(unittest.TestCase):

    def _build_level(self, floor, row_configs):
        total = sum(len(sizes) for sizes in row_configs)
        level = Level(floor, total)
        for row_idx, sizes in enumerate(row_configs):
            for spot_num, size in enumerate(sizes):
                level.spots.append(ParkingSpot(level, row_idx, spot_num, 1, size))
        return level

    def test_level_initial_available_spots_and_validation(self):
        with self.assertRaises(ValueError):
            Level(0, -1)
        level = Level(0, 10)
        self.assertEqual(level.available_spots, 10)

    def test_bus_requires_five_consecutive_large_spots_in_same_row(self):
        lot = ParkingLot(1)
        # Row 0 ends with 3 LARGE spots; Row 1 starts with 3 LARGE spots (cannot wrap).
        # Row 2 has 5 consecutive LARGE spots.
        level = self._build_level(
            0,
            [
                [VehicleSize.COMPACT] * 7 + [VehicleSize.LARGE] * 3,
                [VehicleSize.LARGE] * 3 + [VehicleSize.COMPACT] * 7,
                [VehicleSize.COMPACT] * 2 + [VehicleSize.LARGE] * 5,
            ],
        )
        lot.levels.append(level)

        bus = Bus('BUS-100')
        self.assertTrue(lot.park_vehicle(bus))
        self.assertEqual(len(bus.spots_taken), 5)
        self.assertTrue(all(spot.row == 2 for spot in bus.spots_taken))
        self.assertEqual([s.spot_number for s in bus.spots_taken], [2, 3, 4, 5, 6])
        self.assertEqual(level.available_spots, 22)

        # Double-parking the same bus is rejected.
        self.assertFalse(lot.park_vehicle(bus))
        self.assertIsNone(level.park_vehicle(bus))

        # Clearing frees all 5 spots without skipping due to list mutation.
        bus.clear_spots()
        self.assertEqual(bus.spots_taken, [])
        self.assertEqual(level.available_spots, 27)
        self.assertTrue(all(spot.is_available() for spot in level.spots))

    def test_motorcycle_and_car_fit_rules_and_multilevel_fallback(self):
        lot = ParkingLot(2)
        level0 = self._build_level(0, [[VehicleSize.MOTORCYCLE]])
        level1 = self._build_level(1, [[VehicleSize.COMPACT, VehicleSize.LARGE]])
        lot.levels.extend([level0, level1])

        car1 = Car('CAR-1')
        car2 = Car('CAR-2')
        car3 = Car('CAR-3')
        moto = Motorcycle('MOTO-1')

        # Car skips motorcycle-only spot on level 0 and parks on level 1.
        self.assertTrue(lot.park_vehicle(car1))
        self.assertEqual(car1.spots_taken[0].level, level1)
        self.assertTrue(lot.park_vehicle(car2))
        self.assertFalse(lot.park_vehicle(car3))

        # Motorcycle fits in motorcycle spot on level 0.
        self.assertTrue(lot.park_vehicle(moto))
        self.assertEqual(moto.spots_taken[0].level, level0)

        # Removing mismatched vehicle raises ValueError.
        with self.assertRaises(ValueError):
            car1.spots_taken[0].remove_vehicle(car2)

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'parking_lot.py').read_text(encoding='utf-8')
        nb_raw = (here / 'parking_lot.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile parking_lot.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'parking_lot.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
