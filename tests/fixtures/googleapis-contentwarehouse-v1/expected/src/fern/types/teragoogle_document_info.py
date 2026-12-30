

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .g_document_base import GDocumentBase
from .teragoogle_document_info_attachment import TeragoogleDocumentInfoAttachment
from .teragoogle_document_info_section import TeragoogleDocumentInfoSection
from .teragoogle_document_info_section_type import TeragoogleDocumentInfoSectionType


class TeragoogleDocumentInfo(UniversalBaseModel):
    """
    The docshards are a FlatSSTable from (64-bit) urlfp to data containing the information found in this protocol buffer. (It's not actually one of these PBs for various performance reasons; instead, the DocumentFormat class handles serialization and deserialization in our own way) Next available ID: 37
    """

    attachment: typing.Optional[typing.List[TeragoogleDocumentInfoAttachment]] = None
    average_term_weight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="averageTermWeight"),
        pydantic.Field(
            alias="averageTermWeight",
            description="The average weight of terms in the document. If not available, there will be no term weight averaging: font sizes will be taken literally from the document HTML.",
        ),
    ] = None
    """
    The average weight of terms in the document. If not available, there will be no term weight averaging: font sizes will be taken literally from the document HTML.
    """

    doc: typing.Optional[GDocumentBase] = pydantic.Field(default=None)
    """
    The document itself. If present, the docservers parse the contents to create a mustang repository.
    """

    extended_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="extendedDocid"),
        pydantic.Field(
            alias="extendedDocid",
            description="The serialized ExtendedDocId, needed to construct a proper docinfo response if the docinfo request is missing it and it's present.",
        ),
    ] = None
    """
    The serialized ExtendedDocId, needed to construct a proper docinfo response if the docinfo request is missing it and it's present.
    """

    global_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="globalDocid"),
        pydantic.Field(
            alias="globalDocid",
            description="the global docid, we need it in the docservers (Continuum mode) to construct proper docinfo response when the docinfo request does not contain a valid global docid",
        ),
    ] = None
    """
    the global docid, we need it in the docservers (Continuum mode) to construct proper docinfo response when the docinfo request does not contain a valid global docid
    """

    original_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originalEncoding"),
        pydantic.Field(alias="originalEncoding", description="If the original encoding isn't UTF8"),
    ] = None
    """
    If the original encoding isn't UTF8
    """

    section: typing.Optional[typing.List[TeragoogleDocumentInfoSection]] = None
    section_type: typing_extensions.Annotated[
        typing.Optional[TeragoogleDocumentInfoSectionType],
        FieldMetadata(alias="sectionType"),
        pydantic.Field(alias="sectionType", description="Indicates format of 'tokens' field in all Section entries."),
    ] = None
    """
    Indicates format of 'tokens' field in all Section entries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
