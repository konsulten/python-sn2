"""Constants for SN2 device models."""

from typing import Final

SWITCH_MODELS: Final = ["WBR-01"]
PLUG_MODELS: Final = ["WPR-01", "WPO-01"]
LIGHT_MODELS: Final = ["WBD-01", "WPD-01"]
IN_WALL_MODELS: Final = ["WBR-01", "WBD-01"]
WATER_LEAK_SENSOR_MODELS: Final = ["WLS-01"]

# Power source ("ps") reported in battery_data messages
POWER_SOURCE_BATTERY: Final = 1
POWER_SOURCE_USB: Final = 2

DEVICE_PORT: Final = 3000
CONNECTION_TIMEOUT_IN_SECONDS: Final = 10.0
