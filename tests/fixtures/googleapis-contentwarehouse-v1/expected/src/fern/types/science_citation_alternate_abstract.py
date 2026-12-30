

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_citation_alternate_abstract_abstract_display import ScienceCitationAlternateAbstractAbstractDisplay


class ScienceCitationAlternateAbstract(UniversalBaseModel):
    """
    There are templated functions that fill the abstract fields designed to take either ScienceCitation or ScienceCitation::AlternateAbstract, so these field names must match those used for the primary abstract.
    """

    abstract_display: typing_extensions.Annotated[
        typing.Optional[ScienceCitationAlternateAbstractAbstractDisplay],
        FieldMetadata(alias="AbstractDisplay"),
        pydantic.Field(alias="AbstractDisplay"),
    ] = None
    abstract_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractHtml"),
        pydantic.Field(
            alias="AbstractHtml", description="Version of abstract field for display. This may contain XML/HTML tags."
        ),
    ] = None
    """
    Version of abstract field for display. This may contain XML/HTML tags.
    """

    abstract_html_left_over: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractHtmlLeftOver"),
        pydantic.Field(
            alias="AbstractHtmlLeftOver",
            description="Leftovers from AbstractHtml. These are usually unrecognized xml/html entities or xml/html tags",
        ),
    ] = None
    """
    Leftovers from AbstractHtml. These are usually unrecognized xml/html entities or xml/html tags
    """

    abstract_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AbstractLanguage"), pydantic.Field(alias="AbstractLanguage")
    ] = None
    abstract_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AbstractText"), pydantic.Field(alias="AbstractText")
    ] = None
    abstract_type_from_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractTypeFromSource"),
        pydantic.Field(
            alias="AbstractTypeFromSource",
            description="The original (unnormalized) type of an abstract. AbstractDisplay holds a normalized type deduced from things like tagnames, tag-attributes, keywords in documents or the placement of the abstract in the document. This field is meant for the type of the abstract identified explicitly by the source document. E.g., the value of the 'abstract-type' attribute from a tag in XML ('primary abstract', 'summary', 'highlights' etc.).",
        ),
    ] = None
    """
    The original (unnormalized) type of an abstract. AbstractDisplay holds a normalized type deduced from things like tagnames, tag-attributes, keywords in documents or the placement of the abstract in the document. This field is meant for the type of the abstract identified explicitly by the source document. E.g., the value of the 'abstract-type' attribute from a tag in XML ('primary abstract', 'summary', 'highlights' etc.).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
