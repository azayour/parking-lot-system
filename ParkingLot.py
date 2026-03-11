from enum import Enum, auto
from datetime import datetime

class VehicleType(Enum):
    CAR = auto()
    TRUCK = auto ()
    MOTORCYCLE = auto()


class SpotType(Enum):
    COMPACT =  auto()
    LARGE =  auto()
    MOTORCYCLE =  auto()

class Vehicle:
    def __init__(self, license_plate, vehicle_type):
        self.license_plate = license_plate
        self.vehicle_type = vehicle_type
    
    def get_type(self):
        return self.vehicle_type


class Car(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleType.CAR)


class Truck(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleType.TRUCK)


class Motorcycle(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleType.MOTORCYCLE)

class ParkingSpot():
    def __init__(self, spot_id, spot_type):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.is_occupied = False
        self.vehicle = None

    def can_fit_vehicle(self, vehicle):
        if self.is_occupied:
            return False
        
        vehicle_type = vehicle.get_type()

        if vehicle_type == VehicleType.MOTORCYCLE:
            return True
        
        if vehicle_type ==  VehicleType.CAR:
            if self.spot_type == SpotType.LARGE or self.spot_type == SpotType.COMPACT:
                return True
        
        if vehicle_type == VehicleType.TRUCK:
            if self.spot_type == SpotType.LARGE:
                return True
        
        return False

    def park(self, vehicle):
        self.vehicle = vehicle
        self.is_occupied = True

    def remove_vehicle(self):
        self.vehicle = None
        self.is_occupied = False
    

class ParkingTicket():
    def __init__(self,ticket_id, vehicle, entry_time, spot):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.entry_time = entry_time
        self.exit_time = None
        self.spot = spot
    
    def close_ticket(self):
        self.exit_time = datetime.now()

    def calculate_fee(self):

        if self.exit_time is None:
            return 0
        
        duration = self.exit_time - self.entry_time
        hours = max(1, duration.total_seconds() / 3600)

        vehicle_type = self.vehicle.get_type()

        if vehicle_type == VehicleType.MOTORCYCLE:
            return hours * 2
        if vehicle_type == VehicleType.CAR:
            return hours * 3
        if vehicle_type == VehicleType.TRUCK:
            return hours * 5 

class ParkingFloor():
    def __init__(self, floor_id, spots):
        self.floor_id = floor_id
        self.spots = spots

    def find_available_spot(self, vehicle):
        for spot in self.spots:
            if spot.can_fit_vehicle(vehicle):
                return spot
        return None

    def get_available_spots(self):
        count = 0
        for spot in self.spots:
            if not spot.is_occupied:
                count += 1
        return count
        
class ParkingLot():
    def __init__(self):
        self.floors = []
        self.active_tickets = {}   # license_plate -> ticket
        self.ticket_counter = 0
        self.total_revenue = 0

    def add_floor(self, floor):
        self.floors.append(floor)

    def park_vehicle(self, vehicle):

        for floor in self.floors:
            spot = floor.find_available_spot(vehicle)

            if spot:
                spot.park(vehicle)

                self.ticket_counter += 1

                ticket = ParkingTicket(
                    self.ticket_counter,
                    vehicle,
                    datetime.now(),
                    spot
                )

                self.active_tickets[vehicle.license_plate] = ticket

                return ticket

        print("Parking Full")
        return None


    def exit_vehicle(self, license_plate):

        if license_plate not in self.active_tickets:
            print("Vehicle not found")
            return

        ticket = self.active_tickets[license_plate]

        ticket.close_ticket()

        fee = ticket.calculate_fee()

        ticket.spot.remove_vehicle()

        self.total_revenue += fee

        del self.active_tickets[license_plate]

        return fee


    def get_total_revenue(self):
        return round(self.total_revenue,2)

# create parking lot
lot = ParkingLot()

# create spots
spots = [
    ParkingSpot(1, SpotType.COMPACT),
    ParkingSpot(2, SpotType.LARGE),
    ParkingSpot(3, SpotType.MOTORCYCLE)
]

# create floor
floor1 = ParkingFloor(1, spots)

# add floor to lot
lot.add_floor(floor1)

# create vehicles
car = Car("ABC123")
truck = Truck("TRK999")
bike = Motorcycle("BIKE7")

# park vehicles
ticket1 = lot.park_vehicle(car)
print("Vehicle parked. Ticket ID:", ticket1.ticket_id)

ticket2 = lot.park_vehicle(truck)
print("Vehicle parked. Ticket ID:", ticket2.ticket_id)

ticket3 = lot.park_vehicle(bike)
print("Vehicle parked. Ticket ID:", ticket3.ticket_id)

# exit vehicle
fee = lot.exit_vehicle("ABC123")
print("Vehicle exited. Fee:", round(fee, 2))

# show revenue
print("Total revenue:", lot.get_total_revenue())



