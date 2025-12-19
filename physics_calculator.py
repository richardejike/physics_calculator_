print("physics_formula_calculator")
print("choose a formula")
print("1.force = mass / accelration")
print("2.velocity = distance / time")
print("3.acceleration = velocity / time")
print("4.work = force * distance")
print("pressure = force / area")

choice = int(input("enter your choice(1-5):"))

if choice == 1:
    mass = float(input("enter your mass(kg):"))
    acceleration = float(input("enter your acceleration(m/s^2):"))
    force = mass * acceleration
    print("force =", force, "kgm/s^2")

elif choice == 2:
    distance = float(input("enter your distance(m):"))
    time = int(input("enter your time(s):"))
    velocity = distance / time
    print("velocity =", velocity, ("m/s"))

elif choice == 3:
    velocity = float(input("enter yor velocity(m/s):"))
    time = float(input("enter your time(s):"))
    acceleration = velocity / time
    print("acceleration =", acceleration, ("m/s^2"))

elif choice == 4:
    force = int(input("enter your force(N):"))
    distance = float(input("enter your distance(m):"))
    work = force * distance
    print("work =",work, ("Nm"))

elif choice == 5:
   force = float(input("enter your force(N):"))
   area = float(input("enter your area(m^2):"))
   pressure = force / area
   print("pressure=", pressure, ("N/m^2"))

print(1(4,6))