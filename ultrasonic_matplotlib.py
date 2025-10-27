import serial
import numpy as np
import matplotlib.pyplot as plt

# Set up serial connection (change port as needed)
ser = serial.Serial('COM3', 9600, timeout=1)

# Sensor labels
SENSOR_LABELS = ["Front", "Left", "Right", "Back"]
NUM_SENSORS = len(SENSOR_LABELS)

#initialize Matplotlib for real-time visualization
plt.ion() # Interactive mode ON
fig, ax = plt.subplots()
bars = ax.bar(SENSOR_LABELS, [0] * NUM_SENSORS, color = ['red', 'blue', 'green', 'purple'])
ax.set_ylim(0, 400) # Set max range ~400 cm
ax.set_ylabel("Distance (cm)")
ax.set_title("Ultrasonic Sensor Readings")

def update_plot(data):
	"""Update the bar chart with new sensor values."""
	for i, bar in enumerate(bars):
		bar.set_height(data[i]) # Update bar height
	plt.draw()
	plt.pause(0.1)
	if plt.get_fignums():
		plt.draw()
	else:
		exit()

try:
	while True:
		if ser.in_waiting > 0:
			line = ser.readline().decode('utf-8').strip() # Read & decode
			try:
				distances = [float(x) for x in line.split(",")]
				if len(distances) == NUM_SENSORS:
					update_plot(distances)
			except ValueError:
				print("Invalid data received: ", line)
except KeyboardInterrupt:
	print("Exiting...")
	ser.close()
	plt.ioff()
	plt.show()