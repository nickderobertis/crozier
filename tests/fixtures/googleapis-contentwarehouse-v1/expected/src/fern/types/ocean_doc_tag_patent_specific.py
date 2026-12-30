

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanDocTagPatentSpecific(UniversalBaseModel):
    """
    Patent specific fields. Currently empty, but need to move the fields below into here at a later date
    """

    application_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationDate"),
        pydantic.Field(alias="applicationDate", description="this is in ONIX format."),
    ] = None
    """
    this is in ONIX format.
    """

    content_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentLanguage"),
        pydantic.Field(
            alias="contentLanguage",
            description='2-letter language of the document such as "en" or "fr" This field was created for plumbing in the OFE API intl patent flow, and is probably not otherwise filled in.',
        ),
    ] = None
    """
    2-letter language of the document such as "en" or "fr" This field was created for plumbing in the OFE API intl patent flow, and is probably not otherwise filled in.
    """

    doc_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="docType"), pydantic.Field(alias="docType")
    ] = None
    document_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentNumber"),
        pydantic.Field(
            alias="documentNumber",
            description="Just the number, no bibkey prefix. Called 'doc number' b/c it could be patent number for patents, application number for applications.",
        ),
    ] = None
    """
    Just the number, no bibkey prefix. Called 'doc number' b/c it could be patent number for patents, application number for applications.
    """

    domestic_classification: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="domesticClassification"),
        pydantic.Field(
            alias="domesticClassification",
            description='US and Int\'l patent classification codes for "related patents".',
        ),
    ] = None
    """
    US and Int'l patent classification codes for "related patents".
    """

    international_classification: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="internationalClassification"),
        pydantic.Field(alias="internationalClassification"),
    ] = None
    issue_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="issueDate"),
        pydantic.Field(alias="issueDate", description="this is in ONIX format."),
    ] = None
    """
    this is in ONIX format.
    """

    patent_assignee: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="patentAssignee"), pydantic.Field(alias="patentAssignee")
    ] = None
    publication_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicationNumber"),
        pydantic.Field(
            alias="publicationNumber",
            description="For applications, the 'publication number' Something like US20071234567A1: 'US' prefix, 4 digit year, 7 digit serial number, 2 character code, all stuck together.",
        ),
    ] = None
    """
    For applications, the 'publication number' Something like US20071234567A1: 'US' prefix, 4 digit year, 7 digit serial number, 2 character code, all stuck together.
    """

    relative_thumbnail_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="relativeThumbnailPath"),
        pydantic.Field(
            alias="relativeThumbnailPath",
            description='Path identifying the image used for the thumbnail of this patent. e.g. "EP1234567B1/imgf0001.png" The client is expected to fill in the rest of the url such as: https://patentimages.storage.googleapis.com/thumbnails/EP1234567B1/imgf0001.png',
        ),
    ] = None
    """
    Path identifying the image used for the thumbnail of this patent. e.g. "EP1234567B1/imgf0001.png" The client is expected to fill in the rest of the url such as: https://patentimages.storage.googleapis.com/thumbnails/EP1234567B1/imgf0001.png
    """

    ten_char_us_classification: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="tenCharUsClassification"),
        pydantic.Field(alias="tenCharUsClassification"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
