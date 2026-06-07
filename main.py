from sensor import get_sensor_values
from sensor import count_active_sensors
from movement import decide_movement

values = get_sensor_values()

active_count = count_active_sensors(values)

action = decide_movement(values)

print("Sensor Values:", values)
print("Active Sensors:", active_count)
print("Robot Action:", action)