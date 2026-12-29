

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocFontSizeStats(UniversalBaseModel):
    """
    Statistics about a particular font size (from CharLabel.FontSize) aggregated over a range of symbols
    """

    font_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fontId"),
        pydantic.Field(alias="fontId", description="CharLabel.FontId and FontSize"),
    ] = None
    """
    CharLabel.FontId and FontSize
    """

    font_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fontSize"), pydantic.Field(alias="fontSize")
    ] = None
    median_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianHeight"),
        pydantic.Field(alias="medianHeight", description="The measurements are in pixels"),
    ] = None
    """
    The measurements are in pixels
    """

    median_line_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineHeight"),
        pydantic.Field(alias="medianLineHeight", description="top to bottom"),
    ] = None
    """
    top to bottom
    """

    median_line_space: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineSpace"),
        pydantic.Field(alias="medianLineSpace", description="bottom to next top in para"),
    ] = None
    """
    bottom to next top in para
    """

    median_line_span: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineSpan"),
        pydantic.Field(alias="medianLineSpan", description="top to next top in para"),
    ] = None
    """
    top to next top in para
    """

    median_width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianWidth"), pydantic.Field(alias="medianWidth")
    ] = None
    num_line_spaces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numLineSpaces"),
        pydantic.Field(
            alias="numLineSpaces", description="Lines (out of num_lines) that have a successor line within their para"
        ),
    ] = None
    """
    Lines (out of num_lines) that have a successor line within their para
    """

    num_lines: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numLines"),
        pydantic.Field(
            alias="numLines",
            description='Line stats for this font. "top" corresponds to the highest ascender and "bottom" to the lowest descender. num_lines = # lines with > 50% symbols having this font',
        ),
    ] = None
    """
    Line stats for this font. "top" corresponds to the highest ascender and "bottom" to the lowest descender. num_lines = # lines with > 50% symbols having this font
    """

    num_symbols: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numSymbols"), pydantic.Field(alias="numSymbols")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
