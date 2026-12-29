

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_image_image_source import AssistantApiCoreTypesImageImageSource
from .assistant_api_core_types_image_source_url_type import AssistantApiCoreTypesImageSourceUrlType


class AssistantApiCoreTypesImage(UniversalBaseModel):
    """
    An image represents the data about an image or a photo. LINT.IfChange NextId: 13
    """

    accessibility_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accessibilityText"),
        pydantic.Field(
            alias="accessibilityText",
            description="A text description of the image to be used for accessibility, e.g. screen readers.",
        ),
    ] = None
    """
    A text description of the image to be used for accessibility, e.g. screen readers.
    """

    app_icon_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appIconIdentifier"),
        pydantic.Field(
            alias="appIconIdentifier",
            description="App identifier. This field is specific to mobile surfaces and stands for app package name for Android surface, and app bundle identifier for iOS. In case identifier is specified but invalid, some default icon will be used, e.g. PackageManager.getDefaultActivityIcon() for Android. If you want to show image for AGSA versions which don't support this field, you can specify source_url as backup.",
        ),
    ] = None
    """
    App identifier. This field is specific to mobile surfaces and stands for app package name for Android surface, and app bundle identifier for iOS. In case identifier is specified but invalid, some default icon will be used, e.g. PackageManager.getDefaultActivityIcon() for Android. If you want to show image for AGSA versions which don't support this field, you can specify source_url as backup.
    """

    badge_image: typing_extensions.Annotated[
        typing.Optional["AssistantApiCoreTypesImage"],
        FieldMetadata(alias="badgeImage"),
        pydantic.Field(
            alias="badgeImage", description="This is the image that is displayed as the badge on the main image."
        ),
    ] = None
    """
    This is the image that is displayed as the badge on the main image.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content of the image in bytes.
    """

    height: typing.Optional[int] = None
    image_source: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesImageImageSource],
        FieldMetadata(alias="imageSource"),
        pydantic.Field(alias="imageSource", description="Indicate the data source where the image is fetched."),
    ] = None
    """
    Indicate the data source where the image is fetched.
    """

    json_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsonContent"),
        pydantic.Field(alias="jsonContent", description="Content of image in form of JSON representation."),
    ] = None
    """
    Content of image in form of JSON representation.
    """

    letter_drawable_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="letterDrawableText"),
        pydantic.Field(
            alias="letterDrawableText",
            description="Text used to generate a letter drawable (a letter icon with color). It will be the default icon if the source_url is empty or cannot be rendered.",
        ),
    ] = None
    """
    Text used to generate a letter drawable (a letter icon with color). It will be the default icon if the source_url is empty or cannot be rendered.
    """

    provider_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerUrl"),
        pydantic.Field(
            alias="providerUrl",
            description="Url of the image provider, which is the website containing the image. For example, https://www.agentx.com.",
        ),
    ] = None
    """
    Url of the image provider, which is the website containing the image. For example, https://www.agentx.com.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(
            alias="sourceUrl", description="The source url of the image. For example, https://www.agentx.com/logo.png"
        ),
    ] = None
    """
    The source url of the image. For example, https://www.agentx.com/logo.png
    """

    source_url_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesImageSourceUrlType],
        FieldMetadata(alias="sourceUrlType"),
        pydantic.Field(alias="sourceUrlType", description="Type of the source url."),
    ] = None
    """
    Type of the source url.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    The width and height of the image in pixels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AssistantApiCoreTypesImage)
