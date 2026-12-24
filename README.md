# arduino

GPS tracker experiments: an Arduino reads a position and a Python script forwards it to a web service.

| Path | Purpose |
|---|---|
| `test_with_gps_device/` | Sketch that reads a serial GPS module with TinyGPS and prints `latitude\|longitude` every 5 seconds. |
| `serial.ino` | Test sketch that prints a fixed coordinate every second, so no GPS module is needed. |
| `Arduino.py` | Python script that reads the coordinates from the serial port and sends them to a SOAP web service. |

**Technology:** Arduino C++, TinyGPS, Python (pyserial, suds).

**Status:** archived. `Arduino.py` has inconsistent indentation and must be fixed before it runs.
