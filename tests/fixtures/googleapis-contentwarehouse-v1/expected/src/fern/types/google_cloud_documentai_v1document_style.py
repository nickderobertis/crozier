

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_style_font_size import GoogleCloudDocumentaiV1DocumentStyleFontSize
from .google_cloud_documentai_v1document_text_anchor import GoogleCloudDocumentaiV1DocumentTextAnchor
from .google_type_color import GoogleTypeColor


class GoogleCloudDocumentaiV1DocumentStyle(UniversalBaseModel):
    """
    Annotation for common text style attributes. This adheres to CSS conventions as much as possible.
    """

    background_color: typing_extensions.Annotated[
        typing.Optional[GoogleTypeColor],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(alias="backgroundColor", description="Text background color."),
    ] = None
    """
    Text background color.
    """

    color: typing.Optional[GoogleTypeColor] = pydantic.Field(default=None)
    """
    Text color.
    """

    font_family: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fontFamily"),
        pydantic.Field(
            alias="fontFamily",
            description="Font family such as `Arial`, `Times New Roman`. https://www.w3schools.com/cssref/pr_font_font-family.asp",
        ),
    ] = None
    """
    Font family such as `Arial`, `Times New Roman`. https://www.w3schools.com/cssref/pr_font_font-family.asp
    """

    font_size: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentStyleFontSize],
        FieldMetadata(alias="fontSize"),
        pydantic.Field(alias="fontSize", description="Font size."),
    ] = None
    """
    Font size.
    """

    font_weight: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fontWeight"),
        pydantic.Field(
            alias="fontWeight",
            description="[Font weight](https://www.w3schools.com/cssref/pr_font_weight.asp). Possible values are `normal`, `bold`, `bolder`, and `lighter`.",
        ),
    ] = None
    """
    [Font weight](https://www.w3schools.com/cssref/pr_font_weight.asp). Possible values are `normal`, `bold`, `bolder`, and `lighter`.
    """

    text_anchor: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentTextAnchor],
        FieldMetadata(alias="textAnchor"),
        pydantic.Field(alias="textAnchor", description="Text anchor indexing into the Document.text."),
    ] = None
    """
    Text anchor indexing into the Document.text.
    """

    text_decoration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textDecoration"),
        pydantic.Field(
            alias="textDecoration",
            description="[Text decoration](https://www.w3schools.com/cssref/pr_text_text-decoration.asp). Follows CSS standard. ",
        ),
    ] = None
    """
    [Text decoration](https://www.w3schools.com/cssref/pr_text_text-decoration.asp). Follows CSS standard. 
    """

    text_style: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textStyle"),
        pydantic.Field(
            alias="textStyle",
            description="[Text style](https://www.w3schools.com/cssref/pr_font_font-style.asp). Possible values are `normal`, `italic`, and `oblique`.",
        ),
    ] = None
    """
    [Text style](https://www.w3schools.com/cssref/pr_font_font-style.asp). Possible values are `normal`, `italic`, and `oblique`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
