

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .embeds_packaging_service_client_type import EmbedsPackagingServiceClientType


class EmbedsPackagingServiceClient(UniversalBaseModel):
    """
    Developers register a client in Google API Console to get the deep-linking feature on Google+ posts or frames about their apps. The client data is stored in this proto.
    """

    android_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="androidPackageName"),
        pydantic.Field(
            alias="androidPackageName", description="Android app's package name to generate the deep-link URI."
        ),
    ] = None
    """
    Android app's package name to generate the deep-link URI.
    """

    ios_app_store_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iosAppStoreId"),
        pydantic.Field(
            alias="iosAppStoreId",
            description="iOS app's App Store ID to generate the App Store URL when app is not installed on device.",
        ),
    ] = None
    """
    iOS app's App Store ID to generate the App Store URL when app is not installed on device.
    """

    ios_bundle_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iosBundleId"),
        pydantic.Field(alias="iosBundleId", description="iOS app's bundle ID to generate the deep-link URI."),
    ] = None
    """
    iOS app's bundle ID to generate the deep-link URI.
    """

    type: typing.Optional[EmbedsPackagingServiceClientType] = pydantic.Field(default=None)
    """
    Type of Google API Console client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
