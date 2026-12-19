"""Data models for device information and settings."""

from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from .constants import (
    LIGHT_MODELS,
    PLUG_MODELS,
    POWER_SOURCE_BATTERY,
    POWER_SOURCE_USB,
    SWITCH_MODELS,
    WATER_LEAK_SENSOR_MODELS,
)


class DeviceType(StrEnum):
    """Type of SystemNexa2 device, derived from the hardware model."""

    SWITCH = "switch"
    PLUG = "plug"
    LIGHT = "light"
    WATER_LEAK_SENSOR = "water_leak_sensor"
    UNKNOWN = "unknown"

    @staticmethod
    def from_model(model: str | None) -> "DeviceType":
        """Return the device type for a hardware model."""
        if model in LIGHT_MODELS:
            return DeviceType.LIGHT
        if model in PLUG_MODELS:
            return DeviceType.PLUG
        if model in SWITCH_MODELS:
            return DeviceType.SWITCH
        if model in WATER_LEAK_SENSOR_MODELS:
            return DeviceType.WATER_LEAK_SENSOR
        return DeviceType.UNKNOWN


@dataclass(frozen=True, slots=True)
class InformationData:
    """Device information data container."""

    model: str
    sw_version: str | None
    hw_version: str | None
    name: str
    wifi_dbm: int | None
    wifi_ssid: str | None
    unique_id: str
    dimmable: bool

    @property
    def device_type(self) -> DeviceType:
        """Return the device type derived from the hardware model."""
        return DeviceType.from_model(self.model)

    @staticmethod
    def from_device_dict(
        info: dict[str, Any],
    ) -> "InformationData":
        """Create InformationData from a dict object."""
        uniq_id = info.get("lcu")
        if uniq_id is None:
            msg = "lcu (unique id) cannot be None, broken/corrupt device?"
            raise ValueError(msg)
        hwm = info.get("hwm")
        if hwm is None:
            msg = "hwm (model) cannot be None, broken/corrupt device?"
            raise ValueError(msg)
        name = info.get("n")
        if name is None:
            msg = "n (name) cannot be None, broken/corrupt device?"
            raise ValueError(msg)
        hw_version = info.get("nhwv")
        return InformationData(
            model=hwm,
            sw_version=info.get("nswv"),
            hw_version=str(hw_version) if hw_version is not None else None,
            name=name,
            wifi_dbm=info.get("wr"),
            wifi_ssid=info.get("ws"),
            unique_id=uniq_id,
            dimmable=hwm in LIGHT_MODELS,
        )


@dataclass(frozen=True, slots=True)
class Settings:
    """Represents device settings with various configuration attributes."""

    name: str | None = None
    disable_physical_button: int | None = None
    disable_433: int | None = None
    disable_led: int | None = None
    diy_mode: int | None = None
    siren_quiet: int | None = None

    @staticmethod
    def from_device_dict(data: dict) -> "Settings":
        """Create a Settings instance from a device dictionary."""
        return Settings(
            name=data.get("name"),
            disable_physical_button=data.get("disable_physical_button"),
            disable_433=data.get("disable_433"),
            disable_led=data.get("disable_led"),
            diy_mode=data.get("diy_mode"),
            siren_quiet=data.get("siren_quiet"),
        )


@dataclass(frozen=True, slots=True)
class BatteryData:
    """
    Battery information reported by battery backed devices (e.g. WLS-01).

    Example message from a WLS-01:
        {"type":"battery_data","value":{"ps":2,"v":2.98,"bp":96.8,"bpr":100,"bi":1}}

    ``bp`` is the battery level in percent, ``v`` the battery voltage and
    ``ps`` the power source (1 = battery, 2 = USB). ``bpr`` and ``bi`` are
    kept raw until their meaning is documented.

    Note that the WLS-01 turns off its local API about a minute after it
    switches to battery power, so no updates are received while on battery.
    """

    battery_level: float | None
    voltage: float | None
    power_source: int | None
    battery_level_raw: int | None
    battery_installed: int | None

    @property
    def external_power(self) -> bool | None:
        """Return True if powered over USB, False if running on battery."""
        if self.power_source == POWER_SOURCE_USB:
            return True
        if self.power_source == POWER_SOURCE_BATTERY:
            return False
        return None

    @staticmethod
    def from_device_dict(data: dict[str, Any]) -> "BatteryData":
        """Create BatteryData from a battery_data message value."""
        return BatteryData(
            battery_level=data.get("bp"),
            voltage=data.get("v"),
            power_source=data.get("ps"),
            battery_level_raw=data.get("bpr"),
            battery_installed=data.get("bi"),
        )
