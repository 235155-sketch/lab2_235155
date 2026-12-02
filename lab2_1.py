import numpy as np

celsius = np.array([28, 32, 35, 30, 27, 33, 31])

print("Celsius:", celsius)
print("Shape:", celsius.shape)
print("Data type:", celsius.dtype)

fahrenheit = celsius * 9 / 5 + 32
print("Fahrenheit:", fahrenheit)

print("Average:", f"{np.mean(celsius):.2f}")
print("Max:", np.max(celsius))
print("Min:", np.min(celsius))

above_30 = celsius > 30
print("Above 30 C:", above_30)