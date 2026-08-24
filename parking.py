import time
from dataclasses import dataclass
from typing import Optional


MAX_SLOTS = 20
REG_NO_LEN = 20


@dataclass
class ParkingSlot:
    slot_number: int
    reg_number: str = ""
    occupied: bool = False
    arrival_time: Optional[float] = None


class ParkingLot:

    def __init__(self, max_slots=MAX_SLOTS):
        self.max_slots = max_slots

        self.slots = [
            ParkingSlot(i + 1)
            for i in range(max_slots)
        ]

    # -------------------------
    # Park Vehicle
    # -------------------------
    def park_vehicle(self, reg_number):

        reg_number = reg_number.strip().upper()

        if not reg_number:
            return False, "Registration number cannot be empty."

        if len(reg_number) >= REG_NO_LEN:
            return False, "Registration number is too long."

        # Check duplicate vehicle
        for slot in self.slots:
            if slot.occupied and slot.reg_number == reg_number:
                return False, f"Vehicle {reg_number} is already parked."

        # Find first empty slot
        for slot in self.slots:

            if not slot.occupied:

                slot.occupied = True
                slot.reg_number = reg_number
                slot.arrival_time = time.time()

                return (
                    True,
                    f"Vehicle parked at slot {slot.slot_number}."
                )

        return False, "Parking lot is full!"

    # -------------------------
    # Remove Vehicle
    # -------------------------
    def remove_vehicle(self, slot_number):

        if slot_number < 1 or slot_number > self.max_slots:
            return False, "Invalid slot number.", None

        slot = self.slots[slot_number - 1]

        if not slot.occupied:
            return (
                False,
                f"Slot {slot_number} is already empty.",
                None
            )

        exit_time = time.time()

        duration = exit_time - slot.arrival_time

        vehicle = slot.reg_number

        # Clear slot
        slot.occupied = False
        slot.reg_number = ""
        slot.arrival_time = None

        return (
            True,
            f"Vehicle {vehicle} removed from slot {slot_number}.",
            duration
        )

    # -------------------------
    # Search Vehicle
    # -------------------------
    def search_vehicle(self, reg_number):

        reg_number = reg_number.strip().upper()

        for slot in self.slots:

            if (
                slot.occupied
                and slot.reg_number == reg_number
            ):
                return slot

        return None

    # -------------------------
    # Statistics
    # -------------------------
    def occupied_count(self):

        return sum(
            slot.occupied
            for slot in self.slots
        )

    def available_count(self):

        return (
            self.max_slots
            - self.occupied_count()
        )

    def occupancy_percentage(self):

        return (
            self.occupied_count()
            / self.max_slots
        ) * 100