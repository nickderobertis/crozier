

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_variant import AssistantContextProviderVariant


class AssistantContextMediaProviderId(UniversalBaseModel):
    """
    IMPORTANT: This proto is being migrated to ProviderId. If you are adding new field, please add to ProviderId as well.
    """

    android_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="androidPackageName"),
        pydantic.Field(
            alias="androidPackageName", description="Unique package name that identifies a Android app of the provider."
        ),
    ] = None
    """
    Unique package name that identifies a Android app of the provider.
    """

    cast_app_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="castAppId"),
        pydantic.Field(alias="castAppId", description="Unique app id that identifies a Cast app of the provider."),
    ] = None
    """
    Unique app id that identifies a Cast app of the provider.
    """

    chrome_os_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chromeOsPackageName"),
        pydantic.Field(
            alias="chromeOsPackageName",
            description="Unique package name that identifies a ChromeOS app of the provider.",
        ),
    ] = None
    """
    Unique package name that identifies a ChromeOS app of the provider.
    """

    home_app_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeAppPackageName"),
        pydantic.Field(
            alias="homeAppPackageName", description="Unique package name that identifies a Home app of the provider."
        ),
    ] = None
    """
    Unique package name that identifies a Home app of the provider.
    """

    ios_bundle_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iosBundleIdentifier"),
        pydantic.Field(
            alias="iosBundleIdentifier", description="Bundle identifier that identifies an iOS app of the provider."
        ),
    ] = None
    """
    Bundle identifier that identifies an iOS app of the provider.
    """

    kai_os_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kaiOsPackageName"),
        pydantic.Field(
            alias="kaiOsPackageName", description="Unique package name that identifies a KaiOS app of the provider."
        ),
    ] = None
    """
    Unique package name that identifies a KaiOS app of the provider.
    """

    kg_provider_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kgProviderKey"),
        pydantic.Field(
            alias="kgProviderKey",
            description="Each onboarded provider has a unique provider key. KG provider keys are string identifiers used to identify a provider in some Media backends since mids, names, etc can change.",
        ),
    ] = None
    """
    Each onboarded provider has a unique provider key. KG provider keys are string identifiers used to identify a provider in some Media backends since mids, names, etc can change.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MID of the provider. A MID is a unique identifier issued by Knowledge Graph for all entities contained in its graph.
    """

    provider_variant: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderVariant],
        FieldMetadata(alias="providerVariant"),
        pydantic.Field(
            alias="providerVariant", description="Provider variant corresponding to the current MediaProviderId."
        ),
    ] = None
    """
    Provider variant corresponding to the current MediaProviderId.
    """

    sip_provider_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sipProviderId"),
        pydantic.Field(
            alias="sipProviderId",
            description="Bundle id that identifies an Session Initiation Protocol (SIP) provider.",
        ),
    ] = None
    """
    Bundle id that identifies an Session Initiation Protocol (SIP) provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
