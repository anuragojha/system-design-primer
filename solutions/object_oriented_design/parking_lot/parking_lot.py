from abc import ABCMeta, abstractmethod
from enum import Enum


class VehicleSize(Enum):

    MOTORCYCLE = 0
    COMPACT = 1
    LARGE = 2


class Vehicle(metaclass=ABCMeta):

    def __init__(self, vehicle_size, license_plate, spot_size):
        self.vehicle_size = vehicle_size
        self.license_plate = license_plate
        self.spot_size = spot_size
        self.spots_taken = []

    def clear_spots(self):
        for spot in list(self.spots_taken):
            spot.remove_vehicle(self)
        self.spots_taken = []

    def take_spot(self, spot):
        if spot not in self.spots_taken:
            self.spots_taken.append(spot)

    @abstractmethod
    def can_fit_in_spot(self, spot):
        pass


class Motorcycle(Vehicle):

    def __init__(self, license_plate):
        super().__init__(VehicleSize.MOTORCYCLE, license_plate, spot_size=1)

    def can_fit_in_spot(self, spot):
        return True


class Car(Vehicle):

    def __init__(self, license_plate):
        super().__init__(VehicleSize.COMPACT, license_plate, spot_size=1)

    def can_fit_in_spot(self, spot):
        return spot.vehicle_size in (VehicleSize.LARGE, VehicleSize.COMPACT)


class Bus(Vehicle):

    def __init__(self, license_plate):
        super().__init__(VehicleSize.LARGE, license_plate, spot_size=5)

    def can_fit_in_spot(self, spot):
        """Checks if a bus can fit in a single large spot."""
        return spot.vehicle_size == VehicleSize.LARGE


class ParkingLot(object):

    def __init__(self, num_levels):
        self.num_levels = num_levels
        self.levels = []  # List of Levels

    def park_vehicle(self, vehicle):
        if vehicle is None or vehicle.spots_taken:
            return False
        for level in self.levels:
            if level.park_vehicle(vehicle) is not None:
                return True
        return False


class Level(object):

    SPOTS_PER_ROW = 10

    def __init__(self, floor, total_spots):
        if total_spots < 0:
            raise ValueError('total_spots must be non-negative')
        self.floor = floor
        self.num_spots = total_spots
        self.available_spots = total_spots
        self.spots = []  # List of ParkingSpots

    def spot_freed(self):
        self.available_spots += 1

    def park_vehicle(self, vehicle):
        if vehicle is None or vehicle.spots_taken:
            return None
        spot = self._find_available_spot(vehicle)
        if spot is None:
            return None
        self._park_starting_at_spot(spot, vehicle)
        return spot

    def _find_available_spot(self, vehicle):
        """Find an available spot where vehicle can fit, or return None"""
        spots_needed = vehicle.spot_size
        if spots_needed <= 0 or len(self.spots) < spots_needed:
            return None
        for index in range(len(self.spots) - spots_needed + 1):
            start_spot = self.spots[index]
            if all(
                self.spots[index + offset].row == start_spot.row
                and self.spots[index + offset].spot_number == start_spot.spot_number + offset
                and self.spots[index + offset].can_fit_vehicle(vehicle)
                for offset in range(spots_needed)
            ):
                return start_spot
        return None

    def _park_starting_at_spot(self, spot, vehicle):
        """Occupy starting at spot.spot_number to vehicle.spot_size."""
        start_index = self.spots.index(spot)
        for index in range(start_index, start_index + vehicle.spot_size):
            self.spots[index].park_vehicle(vehicle)


class ParkingSpot(object):

    def __init__(self, level, row, spot_number, spot_size, vehicle_size):
        self.level = level
        self.row = row
        self.spot_number = spot_number
        self.spot_size = spot_size
        self.vehicle_size = vehicle_size
        self.vehicle = None

    def is_available(self):
        return self.vehicle is None

    def can_fit_vehicle(self, vehicle):
        if vehicle is None or self.vehicle is not None:
            return False
        return vehicle.can_fit_in_spot(self)

    def park_vehicle(self, vehicle):
        if not self.can_fit_vehicle(vehicle):
            return False
        if len(vehicle.spots_taken) >= vehicle.spot_size:
            return False
        self.vehicle = vehicle
        vehicle.take_spot(self)
        if self.level is not None and self.level.available_spots > 0:
            self.level.available_spots -= 1
        return True

    def remove_vehicle(self, vehicle=None):
        if self.vehicle is None:
            return
        if vehicle is not None and self.vehicle is not vehicle:
            raise ValueError('Spot is not occupied by the given vehicle')
        occupied_vehicle = self.vehicle
        self.vehicle = None
        if self in occupied_vehicle.spots_taken:
            occupied_vehicle.spots_taken.remove(self)
        if self.level is not None:
            self.level.spot_freed()
