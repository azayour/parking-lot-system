Parking Lot Management System (Python)
Overview
This project is a simple Parking Lot Management System built in Python using object-oriented programming (OOP). The goal of the project is to simulate how a real parking lot works by managing vehicles, parking spots, tickets, and parking fees.
The system allows different types of vehicles (cars, trucks, and motorcycles) to enter the parking lot, assigns them to an appropriate parking spot, generates a ticket when they park, and calculates the parking fee when they exit.
I built this project to practice object-oriented design, system modeling, and writing clean, structured Python code.
________________________________________
Features
The system currently supports the following functionality:
•	Parking different types of vehicles
•	Managing multiple parking spots
•	Generating a ticket when a vehicle parks
•	Removing vehicles from the lot when they exit
•	Calculating parking fees based on vehicle type
•	Tracking the total revenue collected by the parking lot
•	Handling different vehicle and parking spot types
________________________________________
System Design
The project is organized using several classes to model how a real parking lot works.
Vehicle
The Vehicle class is the base class for all vehicles.
Each vehicle has a license plate and a vehicle type.
Subclasses include:
•	Car
•	Truck
•	Motorcycle
Each subclass automatically sets its own vehicle type.
________________________________________
ParkingSpot
A ParkingSpot represents an individual parking space in the lot.
Each spot has:
•	A spot ID
•	A spot type (Compact, Large, or Motorcycle)
•	A status showing whether the spot is occupied
•	The vehicle currently parked there
The class also determines whether a vehicle can fit in a particular spot.
________________________________________
ParkingTicket
A ParkingTicket is created when a vehicle enters the parking lot.
The ticket stores:
•	Ticket ID
•	Vehicle information
•	Entry time
•	Exit time
•	Assigned parking spot
When the vehicle exits, the ticket calculates the parking fee based on how long the vehicle stayed in the lot.
Parking rates used in this project:
Vehicle Type	Rate
Motorcycle	$2 per hour
Car	$3 per hour
Truck	$5 per hour
________________________________________
ParkingFloor
A ParkingFloor contains multiple parking spots.
Its main responsibility is to:
•	Find an available spot for a vehicle
•	Track how many spots are available
________________________________________
ParkingLot
The ParkingLot class acts as the main controller of the system.
It handles:
•	Adding parking floors
•	Parking vehicles
•	Creating parking tickets
•	Processing vehicle exits
•	Calculating parking fees
•	Tracking total revenue
________________________________________
Technologies Used
This project uses:
•	Python
•	Object-Oriented Programming (OOP)
•	Enums for vehicle and spot types
•	Dictionaries for fast ticket lookup
•	Python’s datetime module for tracking parking time
________________________________________
Example Output
Running the program may produce output like this:
Vehicle parked. Ticket ID: 1
Vehicle parked. Ticket ID: 2
Vehicle parked. Ticket ID: 3
Vehicle exited. Fee: 3.0
Total revenue: 3.0
________________________________________
How to Run the Project
1.	Clone the repository
git clone https://github.com/yourusername/parking-lot-system.git
2.	Navigate to the project folder
cd parking-lot-system
3.	Run the Python file
python parking_lot.py
________________________________________
What I Learned
While working on this project, I practiced:
•	Designing systems using object-oriented programming
•	Modeling real-world problems using classes
•	Organizing code into reusable components
•	Managing program state using dictionaries and objects


Author
Ahmad Zayour
Computer Science Student
