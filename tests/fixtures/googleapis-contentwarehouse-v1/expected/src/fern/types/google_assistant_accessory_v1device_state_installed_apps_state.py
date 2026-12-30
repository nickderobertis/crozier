

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider


class GoogleAssistantAccessoryV1DeviceStateInstalledAppsState(UniversalBaseModel):
    """
    State of the apps currently installed on the device.
    """

    apps: typing.Optional[typing.List[AssistantApiCoreTypesProvider]] = pydantic.Field(default=None)
    """
    List of apps currently installed on the device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
