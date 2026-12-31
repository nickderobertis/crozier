

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_posture_attributes_attributes_value import DevicePostureAttributesAttributesValue


class DevicePostureAttributes(UniversalBaseModel):
    attributes: typing.Optional[typing.Dict[str, DevicePostureAttributesAttributesValue]] = pydantic.Field(default=None)
    """
    Contains all the posture attributes assigned to a node.
    Attribute values can be strings, numbers or booleans.
    """

    expiries: typing.Optional[typing.Dict[str, dt.datetime]] = pydantic.Field(default=None)
    """
    Contains the expiry time for each posture attribute, if set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
