

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_update_custom_device_posture_attributes_request_nodes_value_value_value import (
    BatchUpdateCustomDevicePostureAttributesRequestNodesValueValueValue,
)


class BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue(UniversalBaseModel):
    value: BatchUpdateCustomDevicePostureAttributesRequestNodesValueValueValue = pydantic.Field()
    """
    Attribute value.
    """

    expiry: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Optional expiry time for the attribute.
    If set, Tailscale automatically removes the attribute within
    a few minutes after the specified time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
