

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_web_provider_info_third_party_custom_nlu_info import (
    AssistantApiCoreTypesWebProviderInfoThirdPartyCustomNluInfo,
)


class AssistantApiCoreTypesWebProviderInfo(UniversalBaseModel):
    """
    The web information of the provider. Next ID: 5
    """

    home_storage: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeStorage"),
        pydantic.Field(
            alias="homeStorage",
            description="Serialized storage (context) persisted and retrieved for the app and home.",
        ),
    ] = None
    """
    Serialized storage (context) persisted and retrieved for the app and home.
    """

    localized_app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedAppName"),
        pydantic.Field(alias="localizedAppName", description="The localized app name."),
    ] = None
    """
    The localized app name.
    """

    open_app_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="openAppUrl"),
        pydantic.Field(alias="openAppUrl", description="A URL to open the provider's app."),
    ] = None
    """
    A URL to open the provider's app.
    """

    third_party_custom_nlu_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesWebProviderInfoThirdPartyCustomNluInfo],
        FieldMetadata(alias="thirdPartyCustomNluInfo"),
        pydantic.Field(
            alias="thirdPartyCustomNluInfo",
            description="Info about 3P Custom NLU used in this web provider. TODO(b/321644453) remove when QRewrite is able to call SERoot.",
        ),
    ] = None
    """
    Info about 3P Custom NLU used in this web provider. TODO(b/321644453) remove when QRewrite is able to call SERoot.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
