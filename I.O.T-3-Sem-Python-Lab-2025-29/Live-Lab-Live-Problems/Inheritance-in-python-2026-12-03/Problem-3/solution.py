# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Q.3 Vehicle System)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 10:06 AM

class vehicle:
    def start(self,name):
        print(f"{self.name} is starting")
class car(vehicle):
    name="car"
Car=car()
Car.start("car")
class bike(vehicle):
    name="bike"
Bike=bike()
Bike.start("bike")
