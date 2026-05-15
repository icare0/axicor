import numpy as np
from axicor.encoders import PwmEncoder, PopulationEncoder

# Simple test to verify compilation and execution without errors
enc1 = PwmEncoder(64, 1)
sensors = np.zeros((1, 64), dtype=np.float16)
tx = memoryview(bytearray(100))
enc1.encode_into(sensors, tx, 0)
print("PwmEncoder ok")

enc2 = PopulationEncoder(1, 64, 1)
states = np.zeros((1, 1), dtype=np.float16)
tx2 = memoryview(bytearray(100))
enc2.encode_into(states, tx2, 0)
print("PopulationEncoder ok")
