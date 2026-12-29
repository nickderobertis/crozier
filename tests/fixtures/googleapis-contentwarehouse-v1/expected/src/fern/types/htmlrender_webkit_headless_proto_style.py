

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_offset import HtmlrenderWebkitHeadlessProtoOffset
from .htmlrender_webkit_headless_proto_rectangle import HtmlrenderWebkitHeadlessProtoRectangle
from .htmlrender_webkit_headless_proto_style_background_attachment import (
    HtmlrenderWebkitHeadlessProtoStyleBackgroundAttachment,
)
from .htmlrender_webkit_headless_proto_style_background_gradient_type import (
    HtmlrenderWebkitHeadlessProtoStyleBackgroundGradientType,
)
from .htmlrender_webkit_headless_proto_style_background_image_repeat import (
    HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat,
)
from .htmlrender_webkit_headless_proto_style_background_size import HtmlrenderWebkitHeadlessProtoStyleBackgroundSize
from .htmlrender_webkit_headless_proto_style_border_style_bottom import (
    HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom,
)
from .htmlrender_webkit_headless_proto_style_border_style_left import HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft
from .htmlrender_webkit_headless_proto_style_border_style_right import (
    HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight,
)
from .htmlrender_webkit_headless_proto_style_border_style_top import HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop
from .htmlrender_webkit_headless_proto_style_direction import HtmlrenderWebkitHeadlessProtoStyleDirection
from .htmlrender_webkit_headless_proto_style_display import HtmlrenderWebkitHeadlessProtoStyleDisplay
from .htmlrender_webkit_headless_proto_style_font_style import HtmlrenderWebkitHeadlessProtoStyleFontStyle
from .htmlrender_webkit_headless_proto_style_list_style_type import HtmlrenderWebkitHeadlessProtoStyleListStyleType
from .htmlrender_webkit_headless_proto_style_overflow_x import HtmlrenderWebkitHeadlessProtoStyleOverflowX
from .htmlrender_webkit_headless_proto_style_overflow_y import HtmlrenderWebkitHeadlessProtoStyleOverflowY
from .htmlrender_webkit_headless_proto_style_position import HtmlrenderWebkitHeadlessProtoStylePosition
from .htmlrender_webkit_headless_proto_style_text_align import HtmlrenderWebkitHeadlessProtoStyleTextAlign
from .htmlrender_webkit_headless_proto_style_text_decoration import HtmlrenderWebkitHeadlessProtoStyleTextDecoration
from .htmlrender_webkit_headless_proto_style_visibility import HtmlrenderWebkitHeadlessProtoStyleVisibility


class HtmlrenderWebkitHeadlessProtoStyle(UniversalBaseModel):
    """
    Next id: 54 Font and text decorations:
    """

    background_attachment: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBackgroundAttachment],
        FieldMetadata(alias="backgroundAttachment"),
        pydantic.Field(alias="backgroundAttachment"),
    ] = None
    background_color_argb: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="backgroundColorArgb"),
        pydantic.Field(alias="backgroundColorArgb", description="Background color encoded as ARGB"),
    ] = None
    """
    Background color encoded as ARGB
    """

    background_gradient_color_stop_argb: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="backgroundGradientColorStopArgb"),
        pydantic.Field(alias="backgroundGradientColorStopArgb"),
    ] = None
    background_gradient_repeat: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="backgroundGradientRepeat"),
        pydantic.Field(alias="backgroundGradientRepeat"),
    ] = None
    background_gradient_type: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBackgroundGradientType],
        FieldMetadata(alias="backgroundGradientType"),
        pydantic.Field(alias="backgroundGradientType"),
    ] = None
    background_image_repeat: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat],
        FieldMetadata(alias="backgroundImageRepeat"),
        pydantic.Field(alias="backgroundImageRepeat"),
    ] = None
    background_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="backgroundImageUrl"),
        pydantic.Field(alias="backgroundImageUrl", description="The url of the background image in the first layer."),
    ] = None
    """
    The url of the background image in the first layer.
    """

    background_image_x_pos: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="backgroundImageXPos"),
        pydantic.Field(alias="backgroundImageXPos", description="Background image position (x, y)."),
    ] = None
    """
    Background image position (x, y).
    """

    background_image_y_pos: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="backgroundImageYPos"),
        pydantic.Field(alias="backgroundImageYPos"),
    ] = None
    background_size: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBackgroundSize],
        FieldMetadata(alias="backgroundSize"),
        pydantic.Field(alias="backgroundSize"),
    ] = None
    background_size_height: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="backgroundSizeHeight"),
        pydantic.Field(alias="backgroundSizeHeight"),
    ] = None
    background_size_width: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="backgroundSizeWidth"),
        pydantic.Field(
            alias="backgroundSizeWidth",
            description="Only present (but may be missing) if background_size == SIZE_LENGTH.",
        ),
    ] = None
    """
    Only present (but may be missing) if background_size == SIZE_LENGTH.
    """

    border_color_argb_bottom: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="borderColorArgbBottom"),
        pydantic.Field(alias="borderColorArgbBottom"),
    ] = None
    border_color_argb_left: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="borderColorArgbLeft"), pydantic.Field(alias="borderColorArgbLeft")
    ] = None
    border_color_argb_right: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="borderColorArgbRight"), pydantic.Field(alias="borderColorArgbRight")
    ] = None
    border_color_argb_top: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="borderColorArgbTop"), pydantic.Field(alias="borderColorArgbTop")
    ] = None
    border_pixel_width_bottom: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="borderPixelWidthBottom"),
        pydantic.Field(alias="borderPixelWidthBottom"),
    ] = None
    border_pixel_width_left: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="borderPixelWidthLeft"), pydantic.Field(alias="borderPixelWidthLeft")
    ] = None
    border_pixel_width_right: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="borderPixelWidthRight"),
        pydantic.Field(alias="borderPixelWidthRight"),
    ] = None
    border_pixel_width_top: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="borderPixelWidthTop"), pydantic.Field(alias="borderPixelWidthTop")
    ] = None
    border_style_bottom: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom],
        FieldMetadata(alias="borderStyleBottom"),
        pydantic.Field(alias="borderStyleBottom"),
    ] = None
    border_style_left: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft],
        FieldMetadata(alias="borderStyleLeft"),
        pydantic.Field(alias="borderStyleLeft"),
    ] = None
    border_style_right: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight],
        FieldMetadata(alias="borderStyleRight"),
        pydantic.Field(alias="borderStyleRight"),
    ] = None
    border_style_top: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop],
        FieldMetadata(alias="borderStyleTop"),
        pydantic.Field(alias="borderStyleTop"),
    ] = None
    clip: typing.Optional[HtmlrenderWebkitHeadlessProtoRectangle] = pydantic.Field(default=None)
    """
    Default value for clip is "auto", which is represented here as !has_clip().
    """

    direction: typing.Optional[HtmlrenderWebkitHeadlessProtoStyleDirection] = None
    display: typing.Optional[HtmlrenderWebkitHeadlessProtoStyleDisplay] = None
    font_family: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fontFamily"),
        pydantic.Field(
            alias="fontFamily",
            description="`font_family` is the `font-family` computed style, not necessarily the actual font. https://developer.mozilla.org/en-US/docs/Web/CSS/font-family. Note that it may contain multiple font families, not just one.",
        ),
    ] = None
    """
    `font_family` is the `font-family` computed style, not necessarily the actual font. https://developer.mozilla.org/en-US/docs/Web/CSS/font-family. Note that it may contain multiple font families, not just one.
    """

    font_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fontSize"), pydantic.Field(alias="fontSize")
    ] = None
    font_style: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleFontStyle],
        FieldMetadata(alias="fontStyle"),
        pydantic.Field(alias="fontStyle"),
    ] = None
    font_weight: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fontWeight"), pydantic.Field(alias="fontWeight")
    ] = None
    foreground_color_argb: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="foregroundColorArgb"),
        pydantic.Field(alias="foregroundColorArgb", description="Foreground color encoded as ARGB"),
    ] = None
    """
    Foreground color encoded as ARGB
    """

    has_background: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasBackground"),
        pydantic.Field(
            alias="hasBackground",
            description="Starting from Chromium, has_background is set when there is a non-empty specification for background_image, whether it be a url, gradient or other cases, such as cross-fade. Besides setting this field, We additionally parse url and gradient cases and populate some of the following background fields.",
        ),
    ] = None
    """
    Starting from Chromium, has_background is set when there is a non-empty specification for background_image, whether it be a url, gradient or other cases, such as cross-fade. Besides setting this field, We additionally parse url and gradient cases and populate some of the following background fields.
    """

    list_style_image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="listStyleImageUrl"), pydantic.Field(alias="listStyleImageUrl")
    ] = None
    list_style_type: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleListStyleType],
        FieldMetadata(alias="listStyleType"),
        pydantic.Field(alias="listStyleType"),
    ] = None
    margin_bottom: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="marginBottom"),
        pydantic.Field(alias="marginBottom"),
    ] = None
    margin_left: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="marginLeft"),
        pydantic.Field(alias="marginLeft"),
    ] = None
    margin_right: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="marginRight"),
        pydantic.Field(alias="marginRight"),
    ] = None
    margin_top: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="marginTop"),
        pydantic.Field(alias="marginTop", description="Margin"),
    ] = None
    """
    Margin
    """

    opacity: typing.Optional[float] = None
    overflow_x: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleOverflowX],
        FieldMetadata(alias="overflowX"),
        pydantic.Field(alias="overflowX"),
    ] = None
    overflow_y: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleOverflowY],
        FieldMetadata(alias="overflowY"),
        pydantic.Field(alias="overflowY"),
    ] = None
    padding_bottom: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="paddingBottom"),
        pydantic.Field(alias="paddingBottom"),
    ] = None
    padding_left: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="paddingLeft"),
        pydantic.Field(alias="paddingLeft"),
    ] = None
    padding_right: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="paddingRight"),
        pydantic.Field(alias="paddingRight"),
    ] = None
    padding_top: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoOffset],
        FieldMetadata(alias="paddingTop"),
        pydantic.Field(alias="paddingTop", description="Padding"),
    ] = None
    """
    Padding
    """

    position: typing.Optional[HtmlrenderWebkitHeadlessProtoStylePosition] = None
    referenced_resource_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="referencedResourceIndex"),
        pydantic.Field(
            alias="referencedResourceIndex",
            description="List of referenced resource indexes for any resources that this style references. (e.g. background images.) (see document.proto)",
        ),
    ] = None
    """
    List of referenced resource indexes for any resources that this style references. (e.g. background images.) (see document.proto)
    """

    text_align: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleTextAlign],
        FieldMetadata(alias="textAlign"),
        pydantic.Field(alias="textAlign"),
    ] = None
    text_decoration: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoStyleTextDecoration],
        FieldMetadata(alias="textDecoration"),
        pydantic.Field(alias="textDecoration"),
    ] = None
    text_shadow_color_argb: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="textShadowColorArgb"), pydantic.Field(alias="textShadowColorArgb")
    ] = None
    visibility: typing.Optional[HtmlrenderWebkitHeadlessProtoStyleVisibility] = None
    z_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="zIndex"),
        pydantic.Field(
            alias="zIndex", description='Default value for z-index is "auto" which means "inherit from parent".'
        ),
    ] = None
    """
    Default value for z-index is "auto" which means "inherit from parent".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
