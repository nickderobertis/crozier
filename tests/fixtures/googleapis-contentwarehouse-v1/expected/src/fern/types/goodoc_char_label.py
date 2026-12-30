

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocCharLabel(UniversalBaseModel):
    """
    Font label
    """

    base_line: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="BaseLine"),
        pydantic.Field(
            alias="BaseLine", description="The shift of a character from the base line of the string in pixels"
        ),
    ] = None
    """
    The shift of a character from the base line of the string in pixels
    """

    character_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CharacterHeight"),
        pydantic.Field(alias="CharacterHeight", description="Height of small characters in pixels on the source image"),
    ] = None
    """
    Height of small characters in pixels on the source image
    """

    color: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Color"),
        pydantic.Field(alias="Color", description="The foreground color of the symbol; the default color is 0 (black)"),
    ] = None
    """
    The foreground color of the symbol; the default color is 0 (black)
    """

    confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Confidence"),
        pydantic.Field(
            alias="Confidence", description="Symbol recognition confidence from OCR. Range depends upon OCR Engine."
        ),
    ] = None
    """
    Symbol recognition confidence from OCR. Range depends upon OCR Engine.
    """

    font_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FontId"),
        pydantic.Field(alias="FontId", description="The font ID refers to the fonts table in the document header"),
    ] = None
    """
    The font ID refers to the fonts table in the document header
    """

    font_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FontSize"),
        pydantic.Field(
            alias="FontSize",
            description='Size in points (JFYI: point is 1/72"). This is rounded to the nearest whole number.',
        ),
    ] = None
    """
    Size in points (JFYI: point is 1/72"). This is rounded to the nearest whole number.
    """

    font_size_float: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="FontSizeFloat"),
        pydantic.Field(alias="FontSizeFloat", description="Size in points represented as float."),
    ] = None
    """
    Size in points represented as float.
    """

    font_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="FontType"), pydantic.Field(alias="FontType")
    ] = None
    has_uncertain_height: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="HasUncertainHeight"),
        pydantic.Field(alias="HasUncertainHeight", description="If CharacterHeight is defined uncertainly"),
    ] = None
    """
    If CharacterHeight is defined uncertainly
    """

    horizontal_scale: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HorizontalScale"),
        pydantic.Field(
            alias="HorizontalScale",
            description="The horizontal scaling for a character, in percents. The default value for this property is 100, which corresponds to no scaling.",
        ),
    ] = None
    """
    The horizontal scaling for a character, in percents. The default value for this property is 100, which corresponds to no scaling.
    """

    is_bold: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsBold"), pydantic.Field(alias="IsBold")
    ] = None
    is_italic: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsItalic"), pydantic.Field(alias="IsItalic")
    ] = None
    is_small_caps: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsSmallCaps"), pydantic.Field(alias="IsSmallCaps")
    ] = None
    is_strikeout: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsStrikeout"), pydantic.Field(alias="IsStrikeout")
    ] = None
    is_subscript: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsSubscript"), pydantic.Field(alias="IsSubscript")
    ] = None
    is_superscript: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsSuperscript"), pydantic.Field(alias="IsSuperscript")
    ] = None
    is_suspicious: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsSuspicious"),
        pydantic.Field(
            alias="IsSuspicious",
            description='If OCR Engine marked the character as "suspicious" (this character is likely to be recognized incorrectly).',
        ),
    ] = None
    """
    If OCR Engine marked the character as "suspicious" (this character is likely to be recognized incorrectly).
    """

    is_underlined: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsUnderlined"), pydantic.Field(alias="IsUnderlined")
    ] = None
    not_ocrable_per_qa: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="NotOcrablePerQA"),
        pydantic.Field(
            alias="NotOcrablePerQA",
            description="True if a QA operator has marked this as not OCRable. This is used for complex equations, scripts that the operator can't type, or handwriting.",
        ),
    ] = None
    """
    True if a QA operator has marked this as not OCRable. This is used for complex equations, scripts that the operator can't type, or handwriting.
    """

    penalty: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Penalty"),
        pydantic.Field(
            alias="Penalty",
            description="Symbol-level penalty from the garbage text detector. Lower is better; range = [0,100].",
        ),
    ] = None
    """
    Symbol-level penalty from the garbage text detector. Lower is better; range = [0,100].
    """

    serif_probability: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="SerifProbability"),
        pydantic.Field(
            alias="SerifProbability", description="The probability that a character is written with a Serif font"
        ),
    ] = None
    """
    The probability that a character is written with a Serif font
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
