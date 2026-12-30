

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .embeds_packaging_service_client import EmbedsPackagingServiceClient


class EmbedsDeepLinkData(UniversalBaseModel):
    """
    Deep-linking data is used to construct a deep-link URI for an activity or frame's embed, such that on click, the user is taken to the right place in a mobile app. If the app is not installed, the user is taken to the app store. If not on mobile, an analogous web uri is used.
    """

    app_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appId"),
        pydantic.Field(alias="appId", description="Application ID (or project ID) from Google API Console."),
    ] = None
    """
    Application ID (or project ID) from Google API Console.
    """

    client: typing.Optional[typing.List[EmbedsPackagingServiceClient]] = pydantic.Field(default=None)
    """
    The data for a Google API Console client is entered by a developer during client registration and is stored in PackagingService.
    """

    deep_link_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deepLinkId"),
        pydantic.Field(
            alias="deepLinkId",
            description='The ID for non-URL content. Embeds may either have no analogous web presence or prefer a native mobile experience if supported. In the case of no web presence, instead of setting the "url" field of an embed, such developers will set this field and other content fields, e.g. thumbnail, title, description. If set, this field is used to construct the deep-link URI. Note that the native experience is preferred over the web link and the web link is used as a fallback.',
        ),
    ] = None
    """
    The ID for non-URL content. Embeds may either have no analogous web presence or prefer a native mobile experience if supported. In the case of no web presence, instead of setting the "url" field of an embed, such developers will set this field and other content fields, e.g. thumbnail, title, description. If set, this field is used to construct the deep-link URI. Note that the native experience is preferred over the web link and the web link is used as a fallback.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Analogous web presence. Used as desktop fallback or when no native link data is present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
