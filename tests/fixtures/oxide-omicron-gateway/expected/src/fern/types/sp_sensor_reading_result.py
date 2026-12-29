

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpSensorReadingResult_Success(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["success"] = "success"
    value: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpSensorReadingResult_DeviceOff(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["device_off"] = "device_off"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpSensorReadingResult_DeviceError(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["device_error"] = "device_error"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpSensorReadingResult_DeviceNotPresent(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["device_not_present"] = "device_not_present"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpSensorReadingResult_DeviceUnavailable(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["device_unavailable"] = "device_unavailable"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpSensorReadingResult_DeviceTimeout(UniversalBaseModel):
    """
    Single reading (or error) from an SP sensor.
    """

    kind: typing.Literal["device_timeout"] = "device_timeout"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpSensorReadingResult = typing_extensions.Annotated[
    typing.Union[
        SpSensorReadingResult_Success,
        SpSensorReadingResult_DeviceOff,
        SpSensorReadingResult_DeviceError,
        SpSensorReadingResult_DeviceNotPresent,
        SpSensorReadingResult_DeviceUnavailable,
        SpSensorReadingResult_DeviceTimeout,
    ],
    pydantic.Field(discriminator="kind"),
]
