# Vehicle-Rental-Management-System
# 🚗 Vehicle Rental Management System

A console-based **Vehicle Rental Management System** built in Python to
demonstrate core Object-Oriented Programming (OOP) principles. The system
allows a rental business to manage its fleet of vehicles, process
rentals and returns, automatically calculate charges, and persist all
data to CSV files so nothing is lost between sessions.

---

## 📌 Project Overview

Renting out vehicles manually — tracking who has what, for how long, and
how much they owe — quickly becomes messy without a system. This
program models that real-world workflow in code:

- A rental company maintains a **fleet** of vehicles (cars and
  motorcycles), each with its own daily rate.
- A **customer** can rent any available vehicle for a chosen number of
  days.
- The system automatically **calculates the total charge** based on the
  vehicle type and rental duration (cars include a fixed insurance fee;
  motorcycles do not).
- When the vehicle comes back, it can be **returned** and made available
  again.
- On exit, the current fleet status and every rental made during the
  session are **saved to CSV files**, so the data persists and can be
  reloaded the next time the program runs.

---

## ✨ Features

- ➕ Add new vehicles (Car or Motorcycle) to the fleet
- 📋 View all vehicles and their current status (Available / Rented)
- 🔑 Rent a vehicle to a customer for a given number of days
- 🔄 Return a rented vehicle
- 💰 Automatic rental charge calculation (varies by vehicle type)
- 💾 Save/load vehicle and rental data using CSV files
- ⚠️ Graceful handling of invalid input and file errors

---

## 🧠 OOP Concepts & How They're Used

| Concept | Where it's used |
|---|---|
| **Classes & Objects** | Six classes in total: `Vehicle`, `Car`, `Motorcycle`, `Customer`, `Rental`, `RentalManager`. Each is instantiated as real objects while the program runs. |
| **Encapsulation** | Every class stores its data in private attributes (`_prefixed`) and exposes them only through getter/setter methods, e.g. `get_rate_per_day()`, `set_rate_per_day()`, `is_rented()`. Setters validate input before changing state. |
| **Inheritance** | `Car` and `Motorcycle` both inherit from `Vehicle`, reusing its constructor via `super().__init__(...)` instead of duplicating code. |
| **Abstraction** | `Vehicle` is an **abstract base class** built with Python's `abc` module (`ABC` + `@abstractmethod`). It cannot be instantiated directly — every subclass is forced to implement `calculate_charge()` and `get_vehicle_type()` in its own way. |
| **File Handling** | `RentalManager` reads/writes `vehicles.csv` (fleet data) and `rentals.csv` (transaction history) using Python's built-in `csv` module. |
| **Exception Handling** | `try/except` blocks catch invalid menu choices, non-numeric input, duplicate vehicle IDs, renting an already-rented vehicle, returning a vehicle that isn't rented, and missing or corrupted CSV files — the program reports a clear message instead of crashing. |

---

## 🗂️ Class Design

```
Vehicle (ABC)
 ├── Car          → adds a fixed insurance fee to the charge
 └── Motorcycle   → charges rate_per_day × days only

Customer          → stores customer id, name, phone

Rental            → links a Vehicle + Customer + days,
                     calculates and stores the total charge

RentalManager     → owns the vehicle fleet and rental history,
                     handles renting, returning, and all file I/O
```

**Charge formula:**
- `Car`: `(rate_per_day × days) + insurance_fee`
- `Motorcycle`: `rate_per_day × days`

---

## 📁 Project Structure

```
vehicle_rental_system.py   → main source code (all classes + console menu)
vehicles.csv                → sample fleet data (loaded automatically on start)
rentals.csv                  → sample/rental history data
README.md                    → this file
---
