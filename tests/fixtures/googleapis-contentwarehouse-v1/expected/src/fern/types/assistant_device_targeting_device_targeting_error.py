

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_device_targeting_device_targeting_error_type import AssistantDeviceTargetingDeviceTargetingErrorType


class AssistantDeviceTargetingDeviceTargetingError(UniversalBaseModel):
    """
    The information associated with an error while selecting the target device. Next ID: 2
    """

    type: typing.Optional[AssistantDeviceTargetingDeviceTargetingErrorType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
