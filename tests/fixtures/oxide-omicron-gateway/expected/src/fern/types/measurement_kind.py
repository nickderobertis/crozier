

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MeasurementKind_Temperature(UniversalBaseModel):
    kind: typing.Literal["temperature"] = "temperature"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_Power(UniversalBaseModel):
    kind: typing.Literal["power"] = "power"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_Current(UniversalBaseModel):
    kind: typing.Literal["current"] = "current"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_Voltage(UniversalBaseModel):
    kind: typing.Literal["voltage"] = "voltage"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_InputCurrent(UniversalBaseModel):
    kind: typing.Literal["input_current"] = "input_current"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_InputVoltage(UniversalBaseModel):
    kind: typing.Literal["input_voltage"] = "input_voltage"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_Speed(UniversalBaseModel):
    kind: typing.Literal["speed"] = "speed"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementKind_CpuTctl(UniversalBaseModel):
    kind: typing.Literal["cpu_tctl"] = "cpu_tctl"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


MeasurementKind = typing_extensions.Annotated[
    typing.Union[
        MeasurementKind_Temperature,
        MeasurementKind_Power,
        MeasurementKind_Current,
        MeasurementKind_Voltage,
        MeasurementKind_InputCurrent,
        MeasurementKind_InputVoltage,
        MeasurementKind_Speed,
        MeasurementKind_CpuTctl,
    ],
    pydantic.Field(discriminator="kind"),
]
