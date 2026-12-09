import importlib

sensors = importlib.import_module("07_sensors")

readings = [62, 84, 71]

print("threshold:", sensors.THRESHOLD)
print("average:", sensors.average(readings))

for r in readings:
    print(r, "->", "ALERT" if sensors.is_alert(r) else "ok")

print("__name__ inside main.py is:", __name__)
print("__name__ inside sensors.py is:", sensors.__name__)

is_alert = sensors.is_alert
print("Direct function access:", is_alert(85))

sn = sensors
print("Module alias:", sn.average(readings))

THRESHOLD = 30.0
print("Local threshold:", THRESHOLD)
print("Module threshold:", sensors.THRESHOLD)