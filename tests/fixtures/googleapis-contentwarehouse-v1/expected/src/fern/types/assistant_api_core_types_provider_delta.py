

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_android_app_info_delta import AssistantApiCoreTypesAndroidAppInfoDelta


class AssistantApiCoreTypesProviderDelta(UniversalBaseModel):
    """
    ProviderDelta. The incremental change, e.g. installation or deletion for Spotify or iHeartRadio. Currently it is for Android only. A few considerations for edge cases: - If the app being deleted is not found from Footprints, it is ignored. - For Footprint upload through Geller, the gPRC response is available for client to retry in the next upload if the upload fails. - For Assistant Request, there is no upload status similar to the current AppCapabilities. Next ID: 4
    """

    android_app_info_delta: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfoDelta],
        FieldMetadata(alias="androidAppInfoDelta"),
        pydantic.Field(alias="androidAppInfoDelta", description="The android app information of the provider."),
    ] = None
    """
    The android app information of the provider.
    """

    fallback_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fallbackUrl"),
        pydantic.Field(alias="fallbackUrl", description="A URL to fallback to if app can not be opened."),
    ] = None
    """
    A URL to fallback to if app can not be opened.
    """

    icon_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iconImageUrl"),
        pydantic.Field(
            alias="iconImageUrl",
            description="Public URL pointing to an icon image for the provider. e.g. https://lh3.googleusercontent.com/UrY7BAZ-XfXGpfkeWg0zCCeo-7ras4DCoRalC_WXXWTK9q5b0Iw7B0YQMsVxZaNB7DM",
        ),
    ] = None
    """
    Public URL pointing to an icon image for the provider. e.g. https://lh3.googleusercontent.com/UrY7BAZ-XfXGpfkeWg0zCCeo-7ras4DCoRalC_WXXWTK9q5b0Iw7B0YQMsVxZaNB7DM
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
