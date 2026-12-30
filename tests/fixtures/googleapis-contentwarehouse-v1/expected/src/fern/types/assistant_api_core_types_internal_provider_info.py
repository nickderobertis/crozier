

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_core_types_internal_provider_info_type import AssistantApiCoreTypesInternalProviderInfoType


class AssistantApiCoreTypesInternalProviderInfo(UniversalBaseModel):
    """
    Info for targeting a feature provided directly by the Assistant surface itself. i.e Could be pointing to AGSA audio player for AUDIO_PLAYER on AGSA.
    """

    type: typing.Optional[AssistantApiCoreTypesInternalProviderInfoType] = pydantic.Field(default=None)
    """
    Specifying which type of internal provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
