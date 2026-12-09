# class Robot:

#     def __init__(self,name,battery=100):
#         self.name=name
#         self.battery=battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"

# class Drone:
#     def __init__(self,name,battery=100):
#         self.name=name
#         self.battery=battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"
#     def fly_to(self,altitude):
#         return f"{self.name} climbing to {altitude} meters"

# print(Robot("Rover",80).report())
# print(Drone("falcon",90).report())
# print(Drone("falcon",90).fly_to(50))
# #----------------------------------------------------------------------------------------------------------
# #to fix the above code we use the concept of inheritance to avoid code duplication and make the code more maintainable. We can create a base class called `RobotBase` that contains the common attributes and methods, and then have both `Robot` and `Drone` inherit from it.
# # the fixed code is as follows:
# class Robot:
#     def __init__(self,name,battery=100):
#         self.name=name
#         self.battery=battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"


# class Drone(Robot):
#     def fly_to(self,altitude):
#         return f"{self.name} climbing to {altitude} meters"

# d=Drone("falcon",90)
# print(d.fly_to(50))
# #-------------------------------------------------------------------------------------------
# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def show(self):
#         print(f"{self.name} [{self.age}]")

# class Student(Person):
#     def __init__(self,name,age,srn):
#         super().__init__(name,age)
#         self.srn=srn
#     def show(self):
#         print(f"{self.name} [{self.age}] SRN: {self.srn}")


# s1=Student("deepa",19,"R25EV045")
# s1.show()
#-------------------------------------------------------------------------------------------------------------
# write a base class Vehicle with name  and wheels and a method called describe.with car(Vehicle) whose constructs takes name and fuel
#passes 4 wheels to the base and whose describe() calls the base version first and then prints the fuel type.
# class Vehicle:
#     def __init__(self,name,wheels):
#         self.name=name
#         self.wheels=wheels
#     def describe(self):
#         print(f"{self.name} | {self.wheels} wheels")

# class Car(Vehicle):
#     def __init__(self,name,wheels,fuel):
#         super().__init__(name,wheels)
#         self.fuel=fuel
#     def describe(self):
#         super().describe()
#         print(f"Fuel type: {self.fuel}")

# c1=Car("Toyota",4,"Petrol")
# c1.describe()
#----------------------------------------------------------------------------------------------
        #Multi level Inheritance
# class Machine:
#     def power_on(self):
#         return "Machine is powered on"
# class Robot(Machine):
#     def move(self):
#         return "Moving on wheels"
# class Drone(Robot):
#     def fly(self):
#         return "Flying"
# D=Drone()
# print(D.power_on())
# print(D.move()) 
# print(D.fly())
#----------------------------------------------------------------------------------------------
        #Hierarchical Inheritance
# class Robot:
#     def __init__(self,name):
#         self.name=name
#     def move(self):
#         return f"{self.name} moving "
    
# class rover(Robot):
#     def move(self):
#         return f"{self.name} moving on wheels"
# class Drone(Robot):
#     def move(self):
#         return f"{self.name} flying"
# for r in [rover("R1"),Drone("D1"),Robot("Basic")]:
#     print(r.move())

#----------------------------------------------------------------------------------------------
# class A:
#     def who(self):
#         return "A"
# class B(A):
#     def who(self):
#         return "B"

# class C(A):
#     def who(self):
#         return "C"

# class D(B,C):
#     pass
# print("D().who ->", D().who())  
# print("MRO:",[k.__name__ for k in D.mro()])

#----------------------------------------------------------------------------------------------
class Battery:
    def __init__(self,capacity_mah):
        self.capacity_mah=capacity_mah
        self.charge=100
    def runtime(self,load_ma):
        return self.capacity_mah* self.charge/100/load_ma

class Robot:
    def __init__(self,name,battery):
        self.name=name  
        self.battery=battery
    def report(self,load_ma):
        hours=self.battery.runtime(load_ma)
        return f"{self.name}: {hours:.2f} h at {load_ma} mA load"
r=Robot("Rover",Battery(10000))
print(r.report(5000))
r.battery.charge=50
#------------------------------------------------------------------------------------

