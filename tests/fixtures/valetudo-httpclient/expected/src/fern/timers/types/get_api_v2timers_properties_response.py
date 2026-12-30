

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2timers_properties_response_supported_actions_item import (
    GetApiV2TimersPropertiesResponseSupportedActionsItem,
)
from .get_api_v2timers_properties_response_supported_pre_actions_item import (
    GetApiV2TimersPropertiesResponseSupportedPreActionsItem,
)


class GetApiV2TimersPropertiesResponse(UniversalBaseModel):
    supported_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[GetApiV2TimersPropertiesResponseSupportedActionsItem]],
        FieldMetadata(alias="supportedActions"),
        pydantic.Field(alias="supportedActions"),
    ] = None
    supported_pre_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[GetApiV2TimersPropertiesResponseSupportedPreActionsItem]],
        FieldMetadata(alias="supportedPreActions"),
        pydantic.Field(alias="supportedPreActions"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
