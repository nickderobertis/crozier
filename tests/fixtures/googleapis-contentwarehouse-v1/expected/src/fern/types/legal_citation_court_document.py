

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_citation_court_document_court import LegalCitationCourtDocumentCourt
from .legal_citation_court_document_opinion_info import LegalCitationCourtDocumentOpinionInfo
from .legal_citation_court_document_per_docket_info import LegalCitationCourtDocumentPerDocketInfo
from .legal_citation_court_document_pub import LegalCitationCourtDocumentPub
from .legal_citation_court_document_unknown_date import LegalCitationCourtDocumentUnknownDate
from .legal_date import LegalDate
from .legal_person import LegalPerson


class LegalCitationCourtDocument(UniversalBaseModel):
    """
    Information about a published version of the document. Not all references/documents will have this because some will be vendor and/or media neutral.
    """

    argued_before: typing_extensions.Annotated[
        typing.Optional[typing.List[LegalPerson]],
        FieldMetadata(alias="ArguedBefore"),
        pydantic.Field(alias="ArguedBefore", description="One entry per judge who listened to the case in this court"),
    ] = None
    """
    One entry per judge who listened to the case in this court
    """

    argued_date: typing_extensions.Annotated[
        typing.Optional[LegalDate], FieldMetadata(alias="ArguedDate"), pydantic.Field(alias="ArguedDate")
    ] = None
    certiorari_court_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CertiorariCourtName"),
        pydantic.Field(
            alias="CertiorariCourtName",
            description="For an appeal, the name of the lower court that sent this up Abbreviation form? Verbose form?",
        ),
    ] = None
    """
    For an appeal, the name of the lower court that sent this up Abbreviation form? Verbose form?
    """

    certiorari_relationship: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CertiorariRelationship"),
        pydantic.Field(alias="CertiorariRelationship"),
    ] = None
    court_term: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CourtTerm"),
        pydantic.Field(alias="CourtTerm", description="Usually the name of a month. Not sure really what it means."),
    ] = None
    """
    Usually the name of a month. Not sure really what it means.
    """

    decided_date: typing_extensions.Annotated[
        typing.Optional[LegalDate],
        FieldMetadata(alias="DecidedDate"),
        pydantic.Field(
            alias="DecidedDate",
            description="Various dates related to the generation of document most of these are opinion-centric",
        ),
    ] = None
    """
    Various dates related to the generation of document most of these are opinion-centric
    """

    filed_date: typing_extensions.Annotated[
        typing.Optional[LegalDate], FieldMetadata(alias="FiledDate"), pydantic.Field(alias="FiledDate")
    ] = None
    memo_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MemoID"),
        pydantic.Field(alias="MemoID", description="Not sure what this is. But I've seen it."),
    ] = None
    """
    Not sure what this is. But I've seen it.
    """

    modified_date: typing_extensions.Annotated[
        typing.Optional[LegalDate], FieldMetadata(alias="ModifiedDate"), pydantic.Field(alias="ModifiedDate")
    ] = None
    syllabus: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Syllabus"),
        pydantic.Field(alias="Syllabus", description="A summary of the document or a syllabus for this document"),
    ] = None
    """
    A summary of the document or a syllabus for this document
    """

    court: typing.Optional[LegalCitationCourtDocumentCourt] = None
    opinioninfo: typing.Optional[typing.List[LegalCitationCourtDocumentOpinionInfo]] = None
    perdocketinfo: typing.Optional[typing.List[LegalCitationCourtDocumentPerDocketInfo]] = None
    pub: typing.Optional[typing.List[LegalCitationCourtDocumentPub]] = None
    unknowndate: typing.Optional[typing.List[LegalCitationCourtDocumentUnknownDate]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
