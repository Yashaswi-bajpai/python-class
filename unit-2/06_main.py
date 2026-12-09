import importlib
sensors = importlib.import_module("07_sensors")

readings = [62, 84, 71]
print("threshold:", sensors.THRESHOLD)
print("average:", sensors.average(readings))
for r in readings:
    print(r, "->", "ALERT" if sensors.is_alert(r) else "ok")

print("__name__inside main.py is:", __name__)
print("__name__ inside sensors.py is:", sensors.__name__)

is_alert = sensors.is_alert
sn = sensors

print(sensors.is_alert(85))
print(is_alert(85))
print(sn.is_alert(85))

THRESHOLD = 30.0
print("my THRESHOLD is", THRESHOLD)
print("is_alert950 says", is_alert(50))