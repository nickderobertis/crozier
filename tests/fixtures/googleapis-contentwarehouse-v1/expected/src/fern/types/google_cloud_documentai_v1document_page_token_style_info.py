

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_color import GoogleTypeColor


class GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo(UniversalBaseModel):
    """
    Font and other text style attributes.
    """

    background_color: typing_extensions.Annotated[
        typing.Optional[GoogleTypeColor],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(alias="backgroundColor", description="Color of the background."),
    ] = None
    """
    Color of the background.
    """

    bold: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is bold (equivalent to font_weight is at least `700`).
    """

    font_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fontSize"),
        pydantic.Field(alias="fontSize", description="Font size in points (`1` point is `¹⁄₇₂` inches)."),
    ] = None
    """
    Font size in points (`1` point is `¹⁄₇₂` inches).
    """

    font_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fontType"),
        pydantic.Field(alias="fontType", description="Name or style of the font."),
    ] = None
    """
    Name or style of the font.
    """

    font_weight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fontWeight"),
        pydantic.Field(
            alias="fontWeight",
            description="TrueType weight on a scale `100` (thin) to `1000` (ultra-heavy). Normal is `400`, bold is `700`.",
        ),
    ] = None
    """
    TrueType weight on a scale `100` (thin) to `1000` (ultra-heavy). Normal is `400`, bold is `700`.
    """

    handwritten: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is handwritten.
    """

    italic: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is italic.
    """

    letter_spacing: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="letterSpacing"),
        pydantic.Field(alias="letterSpacing", description="Letter spacing in points."),
    ] = None
    """
    Letter spacing in points.
    """

    pixel_font_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pixelFontSize"),
        pydantic.Field(
            alias="pixelFontSize",
            description="Font size in pixels, equal to _unrounded font_size_ * _resolution_ ÷ `72.0`.",
        ),
    ] = None
    """
    Font size in pixels, equal to _unrounded font_size_ * _resolution_ ÷ `72.0`.
    """

    smallcaps: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is in small caps.
    """

    strikeout: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is strikethrough.
    """

    subscript: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is a subscript.
    """

    superscript: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is a superscript.
    """

    text_color: typing_extensions.Annotated[
        typing.Optional[GoogleTypeColor],
        FieldMetadata(alias="textColor"),
        pydantic.Field(alias="textColor", description="Color of the text."),
    ] = None
    """
    Color of the text.
    """

    underlined: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the text is underlined.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
