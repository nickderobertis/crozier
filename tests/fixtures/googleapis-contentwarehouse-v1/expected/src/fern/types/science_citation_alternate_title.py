

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationAlternateTitle(UniversalBaseModel):
    """
    alternate titles (including language where available)
    """

    language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Language"), pydantic.Field(alias="Language")
    ] = None
    title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Title"), pydantic.Field(alias="Title")
    ] = None
    title_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TitleHtml"),
        pydantic.Field(alias="TitleHtml", description="Version of title for display. Contains unsanitized HTML/XML."),
    ] = None
    """
    Version of title for display. Contains unsanitized HTML/XML.
    """

    title_html_left_over: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TitleHtmlLeftOver"),
        pydantic.Field(
            alias="TitleHtmlLeftOver",
            description="Leftovers from TitleHtml. These are usually unrecognized xml/html entities or xml/html tags",
        ),
    ] = None
    """
    Leftovers from TitleHtml. These are usually unrecognized xml/html entities or xml/html tags
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
