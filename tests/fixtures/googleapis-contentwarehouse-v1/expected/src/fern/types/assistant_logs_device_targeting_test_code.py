

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_logs_device_targeting_test_code_type import AssistantLogsDeviceTargetingTestCodeType


class AssistantLogsDeviceTargetingTestCode(UniversalBaseModel):
    """
    Test code is used to track special events happening in Device Targeting Library. Next Id: 2
    """

    type: typing.Optional[AssistantLogsDeviceTargetingTestCodeType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
