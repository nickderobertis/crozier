

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_supported_provider_types_supported_types_item import (
    AssistantApiSupportedProviderTypesSupportedTypesItem,
)


class AssistantApiSupportedProviderTypes(UniversalBaseModel):
    """
    Types of providers that are supported by the client. For example, ChromeOS support both web app and Android app (for eligible devices).
    """

    supported_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSupportedProviderTypesSupportedTypesItem]],
        FieldMetadata(alias="supportedTypes"),
        pydantic.Field(alias="supportedTypes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
