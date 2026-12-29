

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MeasurementErrorCode_InvalidSensor(UniversalBaseModel):
    code: typing.Literal["invalid_sensor"] = "invalid_sensor"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_NoReading(UniversalBaseModel):
    code: typing.Literal["no_reading"] = "no_reading"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_NotPresent(UniversalBaseModel):
    code: typing.Literal["not_present"] = "not_present"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_DeviceError(UniversalBaseModel):
    code: typing.Literal["device_error"] = "device_error"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_DeviceUnavailable(UniversalBaseModel):
    code: typing.Literal["device_unavailable"] = "device_unavailable"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_DeviceTimeout(UniversalBaseModel):
    code: typing.Literal["device_timeout"] = "device_timeout"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MeasurementErrorCode_DeviceOff(UniversalBaseModel):
    code: typing.Literal["device_off"] = "device_off"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


MeasurementErrorCode = typing_extensions.Annotated[
    typing.Union[
        MeasurementErrorCode_InvalidSensor,
        MeasurementErrorCode_NoReading,
        MeasurementErrorCode_NotPresent,
        MeasurementErrorCode_DeviceError,
        MeasurementErrorCode_DeviceUnavailable,
        MeasurementErrorCode_DeviceTimeout,
        MeasurementErrorCode_DeviceOff,
    ],
    pydantic.Field(discriminator="code"),
]
