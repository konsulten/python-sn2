"""Python library for SystemNexa2 device integration."""

from sn2.data_model import BatteryData, DeviceType
from sn2.device import (
    BatteryUpdate,
    ConnectionStatus,
    Device,
    DeviceInitializationError,
    InformationData,
    InformationUpdate,
    NotConnectedError,
    OnOffSetting,
    SettingsUpdate,
    StateChange,
)

__version__ = "0.4.0"
__all__ = [
    "BatteryData",
    "BatteryUpdate",
    "ConnectionStatus",
    "Device",
    "DeviceInitializationError",
    "DeviceType",
    "InformationData",
    "InformationUpdate",
    "NotConnectedError",
    "OnOffSetting",
    "SettingsUpdate",
    "StateChange",
]
