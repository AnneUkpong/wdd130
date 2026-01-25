#prompt the user for tire information
width = float(input("Enter the width of the tire in mm (ex 205): "))
aspect_ratio = float(input("Enter the aspect ratio of the tire (ex 60): "))
diameter = float(input("Enter the diameter of the wheel in inches (ex 15): "))
#calculate the volume of the tire
volume = (3.14159 * width**2 * aspect_ratio * (width * aspect_ratio + 2540 * diameter)) / 10000000
#display the volume of the tire
print(f"The approximate volume is volume:.2f} liters")
#Get the current date9no time)
current_date = date.today()
#Append the tire information to a file
with open("volumes.txt", "a") as volumes_file:
    print(f"{current_date}, {width}, {aspect_ratio}, {diameter}, {volume:.2f}", file=volumes_file)

    