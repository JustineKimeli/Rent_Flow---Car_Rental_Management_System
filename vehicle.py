
# vehicle.py
# Encapsulation and Abstraction

from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, registration_number, make, model, year, daily_rate):
        if daily_rate < 0:
            raise ValueError("Daily rate cannot be negative.")

        self.registration_number = registration_number
        self.make = make
        self.model = model
        self.year = year
        self.daily_rate = daily_rate
        self.__available = True

    def display_details(self):
        status = "Available" if self.__available else "Rented"
        print(
            f"{self.year} {self.make} {self.model} "
            f"({self.registration_number}) - {status}"
        )

    def is_available(self):
        return self.__available

    def mark_as_available(self):
        self.__available = True

    def mark_as_rented(self):
        self.__available = False

    @abstractmethod
    def calculate_rental_cost(self, days):
        pass

    def calculate_extra_charge(self, days):
        return 0

    def get_extra_charge_name(self):
        return "Extra Charge"

    @abstractmethod
    def get_vehicle_type(self):
        pass


class EconomyCar(Vehicle):

    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        return self.daily_rate * days

    def get_vehicle_type(self):
        return "EconomyCar"


class SUV(Vehicle):

    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        return self.daily_rate * days

    def calculate_extra_charge(self, days):
        return 2000

    def get_extra_charge_name(self):
        return "Service Charge"

    def get_vehicle_type(self):
        return "SUV"


class LuxuryCar(Vehicle):

    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

        return self.daily_rate * days

    def calculate_extra_charge(self, days):
        basic_cost = self.calculate_rental_cost(days)
        return basic_cost * 0.10

    def get_extra_charge_name(self):
        return "Insurance"

    def get_vehicle_type(self):
        return "LuxuryCar"
