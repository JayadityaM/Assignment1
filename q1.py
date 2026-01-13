# OOPS: Car Rental System

# 1. The car rental system should allow customers to browse and reserve available cars for specific dates.

# 2. Each car should have details such as make, model, year, license plate number, and rental price per day.

# 3. Customers should be able to search for cars based on various criteria, such as car type, price range, and availability.

# 4. The system should handle reservations, including creating, modifying, and canceling reservations.

# 5. The system should keep track of the availability of cars and update their status accordingly.

# 6. The system should handle customer information, including name, contact details, and driver's license information.

# 7. The system should handle payment processing for reservations.

# 8. The system should be able to handle concurrent reservations and ensure data consistency.

from datetime import date

class Car:
    def __init__(self,type,make,model,year,license_plate,rental_price_per_day):
        self.type=type
        self.make=make
        self.model=model
        self.year=year
        self.license_plate=license_plate
        self.rental_price_per_day=rental_price_per_day
        self.reservations = [] #reservations=[(booked_start,booked_end),(booked_start,booked_end),]

    def is_available(self,start,end):
        for booked_start,booked_end in self.reservations:
            if not (end<=booked_start or start>=booked_end): #new booking ends before existinf booking starts or New booking starts after existing booking ends
                return False
        return True
    
    def add_reservation(self,start,end):
        if self.is_available(start,end):
            self.reservations.append((start,end))
        else:
            print("Car is not Available")
    
    def remove_reservation(self,start,end):
        self.reservations.remove((start,end))

    def get_car_details(self):
        return {"make":self.make,"model":self.model,"year":self.year,"license_plate":self.license_plate,"rental_price_per_day":self.rental_price_per_day,"type":self.type}
    
    def calculate_rental_price(self,start,end):
        days=(end-start).days
        return days*self.rental_price_per_day
    
class Customer:
    def __init__(self,id,name,contact,driving_license):
        self.id = id
        self.name = name
        self.contact = contact
        self.driving_license = driving_license

    def get_customer_details(self):
        return {
            "customer_id":self.id,
            "name":self.name,
            "contact":self.contact,
            "driving_license":self.driving_license
        }

class Reservation:
    def __init__(self,reservation_id,car,customer,start,end):
        self.reservation_id=reservation_id
        self.car=car
        self.customer=customer
        self.start=start
        self.end=end
        self.status="Active"

    
    
    def get_reservation_details(self):
        return{
            "reservation_id":self.reservation_id,
            "car": self.car.license_plate,
            "customer": self.customer.name,
            "start":self.start,
            "end":self.end,
            "status":self.status
        }
    def calculate_total_price(self):
        return self.car.calculate_rental_price(self.start,self.end)
    
    def cancel_reservation(self):
        if self.status == "Cancelled":
            return "Reservation is already cancelled"
        self.car.remove_reservation(self.start,self.end)
        self.status="Cancelled"
        return "Reservation Cancelled"

class CarInventory:
    def __init__(self):
        self.cars=[]
    
    def add_car(self,car):
        self.cars.append(car)
    
    def remove_car(self,license_plate):
        self.cars=[car for car in self.cars if car.license_plate!=license_plate]
    
    def get_all_cars(self):
        return self.cars
    def search_by_type(self,type):
        return [
            car for car in self.cars if car.type==type
        ]
    def search_by_price_range(self,min_price,max_price):
        return [
            car for car in self.cars if min_price<=car.rental_price_per_day<=max_price
        ]
    def search_by_availability(self,start,end):
        return [
            car for car in self.cars if car.is_available(start,end)
        ]

class Payment:
    def __init__(self,id,amount):
        self.id=id
        self.amount=amount
        self.status="Pending"
    def process_payment(self):
        self.status="Success"
        return True
    def fail_payment(self):
        self.status="Failed"
        return False
    def refund_payment(self):
        if self.status=="Success":
            self.status="Refunded"
            return True
        return False
    def get_payment_details(self):
        return {
            "id":self.id,
            "amount":self.amount,
            "status":self.status
        }

class CarRentalSystem:
    def __init__(self):
        self.inventory = CarInventory()
        self.customers = {}
        self.reservations = {}

    def add_customer(self, customer):
        self.customers[customer.id] = customer

    def browse_cars(self):
        return self.inventory.get_all_cars()

    def create_reservation(self, reservation):
        car = reservation.car
        if not car.is_available(reservation.start, reservation.end):
            print("Car not available")
            return None

        total_price = reservation.calculate_total_price()
        payment = Payment(reservation.reservation_id, total_price)
        if not payment.process_payment():
            print("Payment Failed")
            return None

        car.add_reservation(reservation.start, reservation.end)
        reservation.payment = payment
        reservation.status = "Active"

        self.reservations[reservation.reservation_id] = reservation
        return reservation

    def cancel_reservation(self, reservation_id):
        reservation = self.reservations.get(reservation_id)
        if not reservation:
            print("Reservation not found")
            return
        reservation.car.remove_reservation(reservation.start, reservation.end)
        reservation.payment.refund_payment()
        reservation.status = "Cancelled"

        del self.reservations[reservation_id]

system = CarRentalSystem()

    # Create cars
car1 = Car("SUV", "Toyota", "Fortuner", 2022, "KA01AB1234", 3000)
car2 = Car("Sedan", "Honda", "City", 2021, "KA01CD5678", 2000)

    # Add cars to inventory
system.inventory.add_car(car1)
system.inventory.add_car(car2)

    # Create customer
customer = Customer(1, "Jay", "9876543210", "DL12345")
system.add_customer(customer)

    # Browse cars
print("Available cars:")
for car in system.browse_cars():
    print(car.get_car_details())

    # Create reservation
start_date = date(2026, 1, 10)
end_date = date(2026, 1, 12)

reservation = Reservation(101, car1, customer, start_date, end_date)
system.create_reservation(reservation)

print("\nReservation created:")
print(reservation.get_reservation_details())

    # Cancel reservation
system.cancel_reservation(101)
print("\nReservation cancelled")
