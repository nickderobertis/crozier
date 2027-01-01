

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileCustomization(UniversalBaseModel):
    accent_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accentColor"), pydantic.Field(alias="accentColor")
    ] = None
    text_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="textColor"), pydantic.Field(alias="textColor")
    ] = None
    muted_text_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mutedTextColor"), pydantic.Field(alias="mutedTextColor")
    ] = None
    page_background_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pageBackgroundColor"), pydantic.Field(alias="pageBackgroundColor")
    ] = None
    section_background_color: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sectionBackgroundColor"),
        pydantic.Field(alias="sectionBackgroundColor"),
    ] = None
    border_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="borderColor"), pydantic.Field(alias="borderColor")
    ] = None
    section_heading_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sectionHeadingColor"), pydantic.Field(alias="sectionHeadingColor")
    ] = None
    font_family: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fontFamily"), pydantic.Field(alias="fontFamily")
    ] = None
    section_spacing: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="sectionSpacing"), pydantic.Field(alias="sectionSpacing")
    ] = None
    page_padding: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="pagePadding"), pydantic.Field(alias="pagePadding")
    ] = None
    body_line_height: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bodyLineHeight"), pydantic.Field(alias="bodyLineHeight")
    ] = None
    heading_line_height: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="headingLineHeight"), pydantic.Field(alias="headingLineHeight")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
