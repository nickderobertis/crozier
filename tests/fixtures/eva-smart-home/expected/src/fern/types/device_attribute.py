

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_attribute_value import DeviceAttributeValue


class DeviceAttribute(UniversalBaseModel):
    """
    Current live attribute and its control metadata. Observed names include
    on for power state and dimLevel for dimmers; thermostats expose their
    own device-specific setpoint and measurement attributes. The same
    attribute route is used to write a live value.
    """

    name: typing.Optional[str] = None
    value: typing.Optional[DeviceAttributeValue] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    min_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minValue"), pydantic.Field(alias="minValue")
    ] = None
    max_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxValue"), pydantic.Field(alias="maxValue")
    ] = None
    step: typing.Optional[float] = None
    options: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
