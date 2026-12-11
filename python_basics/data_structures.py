sensor_reading = [29.4, 27.7, 25.3, 27.5, 28.4, 27.9, 28.9, 30.6, 29.1, 30.2]

print("Original Reading: ")
print(sensor_reading)

print("Minimum reading: " , min(sensor_reading))
print("Maximum reading: " , max(sensor_reading))
print("Average sensor reading: " , sum(sensor_reading)/len(sensor_reading))

print()
print("List after a append: ")
sensor_reading.append(28.3)
print(sensor_reading)

print("List after a remove: ")
sensor_reading.remove(27.7)
print(sensor_reading)

print('\n')
#dictionary
readings = {
    'BME688': {'value': 24, 'unit': 'C'},
    'AS7265x': {'value': 11, 'unit': 'nm'},
    'MQ-135': {'value': 300, 'unit': 'ppm'}
}

print("MQ-135: " , readings['MQ-135'])
print()

for key, value in readings.items():
    print(key, value)

print('\n')
#set
unique_readings = {27.7, 27.5, 27.7, 27.9, 27.5}
print("Unique readings:", unique_readings)