

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_salient_terms_salient_term_set import QualitySalientTermsSalientTermSet
from .repository_webref_document_metadata_language import RepositoryWebrefDocumentMetadataLanguage
from .repository_webref_forwarding_urls import RepositoryWebrefForwardingUrls


class RepositoryWebrefDocumentMetadata(UniversalBaseModel):
    """
    Information about the document which is not produced by webref, typically copied from the docjoin. Next available tag: 15
    """

    crawl_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crawlTime"),
        pydantic.Field(
            alias="crawlTime",
            description="The timestamp of when the document was crawled (if known). Copied from CompositeDoc.Content.CrawlTime.",
        ),
    ] = None
    """
    The timestamp of when the document was crawled (if known). Copied from CompositeDoc.Content.CrawlTime.
    """

    doc_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docFp"),
        pydantic.Field(
            alias="docFp",
            description="Fingerprint of the document. We compute and set this fingerprint when creating the pagesets that we use for evals. Otherwise, this field is not normally set. We use the field to make sure that the human ratings that we have are generated for the same version of the document, otherwise they might be invalid. We do not compute the fingerprint on the fly (e.g. as a fingerprint of the proto buffer serialization of the cdoc) because protocol buffer serialization is not stable.",
        ),
    ] = None
    """
    Fingerprint of the document. We compute and set this fingerprint when creating the pagesets that we use for evals. Otherwise, this field is not normally set. We use the field to make sure that the human ratings that we have are generated for the same version of the document, otherwise they might be invalid. We do not compute the fingerprint on the fly (e.g. as a fingerprint of the proto buffer serialization of the cdoc) because protocol buffer serialization is not stable.
    """

    doc_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docId"),
        pydantic.Field(alias="docId", description="DocId of the annotated document as read from cdoc.doc().docid()."),
    ] = None
    """
    DocId of the annotated document as read from cdoc.doc().docid().
    """

    forwarding_urls: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefForwardingUrls],
        FieldMetadata(alias="forwardingUrls"),
        pydantic.Field(
            alias="forwardingUrls",
            description="Urls that forward to this url. Needed for url -> topical entity entries.",
        ),
    ] = None
    """
    Urls that forward to this url. Needed for url -> topical entity entries.
    """

    is_disambiguation_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDisambiguationPage"),
        pydantic.Field(
            alias="isDisambiguationPage",
            description="Set to true if the document is a known disambiguation page, e.g. https://en.wikipedia.org/wiki/Orange.",
        ),
    ] = None
    """
    Set to true if the document is a known disambiguation page, e.g. https://en.wikipedia.org/wiki/Orange.
    """

    language: typing.Optional[RepositoryWebrefDocumentMetadataLanguage] = pydantic.Field(default=None)
    """
    The document language, as read from doc().content().language(). This is go/language-enum value.
    """

    num_incoming_anchors: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numIncomingAnchors"),
        pydantic.Field(
            alias="numIncomingAnchors",
            description="The (weighted) number of incoming anchors (links from other documents).",
        ),
    ] = None
    """
    The (weighted) number of incoming anchors (links from other documents).
    """

    salient_terms: typing_extensions.Annotated[
        typing.Optional[QualitySalientTermsSalientTermSet],
        FieldMetadata(alias="salientTerms"),
        pydantic.Field(
            alias="salientTerms",
            description="The salient terms for this document. Only set if --webref_doc_metadata_copy_salient_terms is true. Same motivation as the title field above.",
        ),
    ] = None
    """
    The salient terms for this document. Only set if --webref_doc_metadata_copy_salient_terms is true. Same motivation as the title field above.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the document. Only set if --webref_doc_metadata_set_title is true. The idea is that we can use this to more easily learn things like: title contains "restaurants" -> more likely to be a list page.
    """

    total_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalClicks"),
        pydantic.Field(alias="totalClicks", description="The total clicks on this document, taken from navboost data."),
    ] = None
    """
    The total clicks on this document, taken from navboost data.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefDocumentMetadata)
