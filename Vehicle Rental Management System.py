
import csv
from abc import ABC, abstractmethod

# ABSTRACTION + ENCAPSULATION

class Vehicle(ABC):


    def __init__(self, vehicle_id, brand, model, rate_per_day):
        # Private attributes (encapsulation)
        self._vehicle_id = vehicle_id
        self._brand = brand
        self._model = model
        self._rate_per_day = rate_per_day
        self._is_rented = False

    # ---------- Getters ----------
    def get_vehicle_id(self):
        return self._vehicle_id

    def get_brand(self):
        return self._brand

    def get_model(self):
        return self._model

    def get_rate_per_day(self):
        return self._rate_per_day

    def is_rented(self):
        return self._is_rented

    #  Set
    def set_rate_per_day(self, rate):
        if rate <= 0:
            raise ValueError("Rate per day must be a positive number.")
        self._rate_per_day = rate

    def set_rented_status(self, status: bool):
        self._is_rented = status

    #  Abs method 
    @abstractmethod
    def calculate_charge(self, days):
        pass

    @abstractmethod
    def get_vehicle_type(self):
        pass

    def __str__(self):
        status = "Rented" if self._is_rented else "Available"
        return (f"[{self._vehicle_id}] {self.get_vehicle_type()} - "
                f"{self._brand} {self._model} | Rate: {self._rate_per_day}/day | "
                f"Status: {status}")


# INHERI

class Car(Vehicle):
    

    def __init__(self, vehicle_id, brand, model, rate_per_day, insurance_fee=200):
        super().__init__(vehicle_id, brand, model, rate_per_day)
        self._insurance_fee = insurance_fee

    def calculate_charge(self, days):
        return (self._rate_per_day * days) + self._insurance_fee

    def get_vehicle_type(self):
        return "Car"


class Motorcycle(Vehicle):

    def calculate_charge(self, days):
        return self._rate_per_day * days

    def get_vehicle_type(self):
        return "Motorcycle"


# SUPPORTING CLASSES

class Customer:

    def __init__(self, customer_id, name, phone):
        self._customer_id = customer_id
        self._name = name
        self._phone = phone

    def get_customer_id(self):
        return self._customer_id

    def get_name(self):
        return self._name

    def get_phone(self):
        return self._phone

    def __str__(self):
        return f"{self._customer_id} - {self._name} ({self._phone})"


class Rental:

    def __init__(self, rental_id, vehicle, customer, days):
        self._rental_id = rental_id
        self._vehicle = vehicle
        self._customer = customer
        self._days = days
        self._total_charge = vehicle.calculate_charge(days)

    def get_total_charge(self):
        return self._total_charge

    def to_row(self):
        return [
            self._rental_id,
            self._vehicle.get_vehicle_id(),
            self._customer.get_customer_id(),
            self._customer.get_name(),
            self._days,
            self._total_charge,
        ]


# MNG CLASS (handles vehicle list, rentals, etc

class RentalManager:
    def __init__(self, vehicle_file="vehicles.csv", rental_file="rentals.csv"):
        self._vehicles = []
        self._rentals = []
        self._vehicle_file = vehicle_file
        self._rental_file = rental_file

    # ---------- Vehicle management ----------
    def add_vehicle(self, vehicle):
        self._vehicles.append(vehicle)
        print(f"Added: {vehicle}")

    def find_vehicle(self, vehicle_id):
        for v in self._vehicles:
            if v.get_vehicle_id() == vehicle_id:
                return v
        return None

    def display_vehicles(self):
        if not self._vehicles:
            print("No vehicles available.")
            return
        for v in self._vehicles:
            print(v)

    #  Rent / Return
    def rent_vehicle(self, vehicle_id, customer, days):
        vehicle = self.find_vehicle(vehicle_id)
        if vehicle is None:
            raise ValueError(f"Vehicle '{vehicle_id}' not found.")
        if vehicle.is_rented():
            raise ValueError(f"Vehicle '{vehicle_id}' is already rented.")
        if days <= 0:
            raise ValueError("Number of rental days must be positive.")

        vehicle.set_rented_status(True)
        rental_id = f"R{len(self._rentals) + 1:03d}"
        rental = Rental(rental_id, vehicle, customer, days)
        self._rentals.append(rental)

        print(f"Vehicle '{vehicle_id}' rented to {customer.get_name()} "
              f"for {days} day(s). Total charge: {rental.get_total_charge()}")
        return rental

    def return_vehicle(self, vehicle_id):
        vehicle = self.find_vehicle(vehicle_id)
        if vehicle is None:
            raise ValueError(f"Vehicle '{vehicle_id}' not found.")
        if not vehicle.is_rented():
            raise ValueError(f"Vehicle '{vehicle_id}' was not rented.")

        vehicle.set_rented_status(False)
        print(f"Vehicle '{vehicle_id}' has been returned. Thank you!")

    #  File handle
    def load_vehicles(self):
        try:
            with open(self._vehicle_file, "r", newline="") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    vtype = row["type"].strip().lower()
                    if vtype == "car":
                        v = Car(row["vehicle_id"], row["brand"], row["model"],
                                float(row["rate_per_day"]))
                    elif vtype == "motorcycle":
                        v = Motorcycle(row["vehicle_id"], row["brand"], row["model"],
                                       float(row["rate_per_day"]))
                    else:
                        continue
                    v.set_rented_status(row.get("is_rented", "False") == "True")
                    self._vehicles.append(v)
            print(f"Loaded {len(self._vehicles)} vehicle(s) from '{self._vehicle_file}'.")
        except FileNotFoundError:
            print(f"No existing vehicle file found ('{self._vehicle_file}'). "
                  f"Starting with an empty fleet.")
        except (ValueError, KeyError) as e:
            print(f"Error reading vehicle file: {e}")

    def save_vehicles(self):
        try:
            with open(self._vehicle_file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["vehicle_id", "type", "brand", "model",
                                  "rate_per_day", "is_rented"])
                for v in self._vehicles:
                    writer.writerow([v.get_vehicle_id(), v.get_vehicle_type(),
                                      v.get_brand(), v.get_model(),
                                      v.get_rate_per_day(), v.is_rented()])
            print(f"Vehicle data saved to '{self._vehicle_file}'.")
        except IOError as e:
            print(f"Error saving vehicle file: {e}")

    def save_rentals(self):
        try:
            with open(self._rental_file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["rental_id", "vehicle_id", "customer_id",
                                  "customer_name", "days", "total_charge"])
                for r in self._rentals:
                    writer.writerow(r.to_row())
            print(f"Rental records saved to '{self._rental_file}'.")
        except IOError as e:
            print(f"Error saving rental file: {e}")


# CONSOLE MENU (EXCEPTION HANDLING for user input)

def print_menu():
    print("\n===== VEHICLE RENTAL MANAGEMENT SYSTEM =====")
    print("1. Add a vehicle")
    print("2. Display all vehicles")
    print("3. Rent a vehicle")
    print("4. Return a vehicle")
    print("5. Save & Exit")
    print("==============================================")


def main():
    manager = RentalManager()
    manager.load_vehicles()  # load existing fleet at startup, if any

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                vtype = input("Vehicle type (Car/Motorcycle): ").strip().lower()
                vehicle_id = input("Vehicle ID (e.g. V001): ").strip()

                if manager.find_vehicle(vehicle_id):
                    print("A vehicle with that ID already exists.")
                    continue

                brand = input("Brand: ").strip()
                model = input("Model: ").strip()
                rate = float(input("Rate per day: ").strip())

                if vtype == "car":
                    vehicle = Car(vehicle_id, brand, model, rate)
                elif vtype == "motorcycle":
                    vehicle = Motorcycle(vehicle_id, brand, model, rate)
                else:
                    print("Invalid vehicle type. Please choose Car or Motorcycle.")
                    continue

                manager.add_vehicle(vehicle)

            except ValueError:
                print("Invalid input: rate per day must be a number.")

        elif choice == "2":
            manager.display_vehicles()

        elif choice == "3":
            try:
                vehicle_id = input("Vehicle ID to rent: ").strip()
                customer_id = input("Customer ID: ").strip()
                name = input("Customer name: ").strip()
                phone = input("Customer phone: ").strip()
                days = int(input("Number of days: ").strip())

                customer = Customer(customer_id, name, phone)
                manager.rent_vehicle(vehicle_id, customer, days)

            except ValueError as e:
                print(f"Invalid input: {e}")

        elif choice == "4":
            try:
                vehicle_id = input("Vehicle ID to return: ").strip()
                manager.return_vehicle(vehicle_id)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "5":
            manager.save_vehicles()
            manager.save_rentals()
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()