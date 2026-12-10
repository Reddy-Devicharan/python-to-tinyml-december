name = input("Enter your name: ")

message = f"Hello, {name.upper()}. Welcome!"

print(message)


sensor_1 = 29.4
sensor_2 = "26.4"

sensor_2 = float(sensor_2)

add = sensor_1 + sensor_2
print(add)

average = add / 2
print(average)

print()

print(f"{message} , \nAddition of Sensor Readings: {add}, \nAverage read: {average}")

