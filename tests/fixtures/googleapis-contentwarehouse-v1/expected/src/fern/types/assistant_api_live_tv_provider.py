

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider
from .assistant_api_live_tv_provider_provider_type import AssistantApiLiveTvProviderProviderType


class AssistantApiLiveTvProvider(UniversalBaseModel):
    provider_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesProvider],
        FieldMetadata(alias="providerInfo"),
        pydantic.Field(
            alias="providerInfo", description="Contains detailed provider information such as android app package name."
        ),
    ] = None
    """
    Contains detailed provider information such as android app package name.
    """

    provider_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerKey"),
        pydantic.Field(
            alias="providerKey",
            description="A provider enum string for OTT providers. The available key can be found in go/ump-provider-enum For Tuner provider, the provider key would be an ID the tuner app uploaded from TIF. See https://source.android.com/devices/tv",
        ),
    ] = None
    """
    A provider enum string for OTT providers. The available key can be found in go/ump-provider-enum For Tuner provider, the provider key would be an ID the tuner app uploaded from TIF. See https://source.android.com/devices/tv
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiLiveTvProviderProviderType],
        FieldMetadata(alias="providerType"),
        pydantic.Field(alias="providerType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
