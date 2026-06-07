def get_sensor_values():
    sensor_input = input("Enter 6 sensor values: ")
    values = list(map(int, sensor_input))
    return values

def count_active_sensors(values):
    active = list(filter(lambda x: x == 1, values))
    return len(active)
