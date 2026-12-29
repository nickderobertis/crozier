

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .anchors import Anchors
from .classifier_porn_document_data import ClassifierPornDocumentData
from .composite_doc_additional_checksums import CompositeDocAdditionalChecksums
from .composite_doc_alternate_name import CompositeDocAlternateName
from .composite_doc_extra_dup import CompositeDocExtraDup
from .composite_doc_forwarding_dup import CompositeDocForwardingDup
from .composite_doc_included_content import CompositeDocIncludedContent
from .composite_doc_indexing_info import CompositeDocIndexingInfo
from .composite_doc_localized_variations import CompositeDocLocalizedVariations
from .composite_doc_partial_update_info import CompositeDocPartialUpdateInfo
from .composite_doc_quality_signals import CompositeDocQualitySignals
from .composite_doc_robots_info_list import CompositeDocRobotsInfoList
from .composite_doc_subindexid_item import CompositeDocSubindexidItem
from .doc_properties import DocProperties
from .g_document_base import GDocumentBase
from .image_data import ImageData
from .image_repository_video_properties import ImageRepositoryVideoProperties
from .indexing_bad_ssl_certificate import IndexingBadSslCertificate
from .indexing_converter_localized_alternate_name import IndexingConverterLocalizedAlternateName
from .indexing_converter_rich_content_data import IndexingConverterRichContentData
from .indexing_docjoiner_anchor_statistics import IndexingDocjoinerAnchorStatistics
from .indexing_docjoiner_data_version import IndexingDocjoinerDataVersion
from .indexing_embedded_content_embedded_content_info import IndexingEmbeddedContentEmbeddedContentInfo
from .indexing_privacy_access_access_requirements import IndexingPrivacyAccessAccessRequirements
from .local_www_info import LocalWwwInfo
from .per_doc_data import PerDocData
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .ptoken_p_token import PtokenPToken
from .quality_labels_google_label_data import QualityLabelsGoogleLabelData
from .quality_prose_cse_url_info import QualityProseCseUrlInfo
from .quality_timebased_syntactic_date import QualityTimebasedSyntacticDate
from .registration_info import RegistrationInfo
from .richsnippets_page_map import RichsnippetsPageMap
from .sitemap import Sitemap


class CompositeDoc(UniversalBaseModel):
    """
    Protocol record used for collecting together all information about a document. Please consult go/dj-explorer for two basic questions about `CompositeDoc`: - Where should I look up certain information (e.g: pagerank, language)? - What does each field in CompositeDoc mean and who should I contact if I have questions? To add a new field into CompositeDoc, or change existing field's size significantly, please file a ticket at go/dj-new-field, fill in necessary information and get approved by docjoin-access@ team. Next id: 193
    """

    content_checksum96: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ContentChecksum96"),
        pydantic.Field(
            alias="ContentChecksum96",
            description='Visible content checksum as computed by repository::parsehandler::checksum::Checksum96bitsParseHandler. The value is a Fprint96 in "key format" (i.e., by Fprint96::AsKey()).',
        ),
    ] = None
    """
    Visible content checksum as computed by repository::parsehandler::checksum::Checksum96bitsParseHandler. The value is a Fprint96 in "key format" (i.e., by Fprint96::AsKey()).
    """

    access_requirements: typing_extensions.Annotated[
        typing.Optional[IndexingPrivacyAccessAccessRequirements],
        FieldMetadata(alias="accessRequirements"),
        pydantic.Field(
            alias="accessRequirements",
            description="Contains necessary information to enforce row level Docjoin access control.",
        ),
    ] = None
    """
    Contains necessary information to enforce row level Docjoin access control.
    """

    additionalchecksums: typing.Optional[CompositeDocAdditionalChecksums] = None
    alternatename: typing.Optional[typing.List[CompositeDocAlternateName]] = None
    anchor_stats: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerAnchorStatistics],
        FieldMetadata(alias="anchorStats"),
        pydantic.Field(
            alias="anchorStats",
            description="Mark as non-personal since it's an aggregation of anchors. For more details of Search personal data, see go/dma52-search-cdoc-fields.",
        ),
    ] = None
    """
    Mark as non-personal since it's an aggregation of anchors. For more details of Search personal data, see go/dma52-search-cdoc-fields.
    """

    anchors: typing.Optional[Anchors] = pydantic.Field(default=None)
    """
    Mark as non-personal since no personal fields will be populated in `anchors.link_additional_info` and `anchors.additional_info`. For more details of Search personal data, see go/dma52-search-cdoc-fields.
    """

    bad_ssl_certificate: typing_extensions.Annotated[
        typing.Optional[IndexingBadSslCertificate],
        FieldMetadata(alias="badSslCertificate"),
        pydantic.Field(
            alias="badSslCertificate",
            description="This field is present iff the page has a bad SSL certificate itself or in its redirect chain.",
        ),
    ] = None
    """
    This field is present iff the page has a bad SSL certificate itself or in its redirect chain.
    """

    cse_id: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityProseCseUrlInfo]],
        FieldMetadata(alias="cseId"),
        pydantic.Field(alias="cseId"),
    ] = None
    cse_pagerank_cutoff: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="csePagerankCutoff"),
        pydantic.Field(
            alias="csePagerankCutoff",
            description="URL should only be selected for CSE Index if it's pagerank is higher than cse_pagerank_cutoff.",
        ),
    ] = None
    """
    URL should only be selected for CSE Index if it's pagerank is higher than cse_pagerank_cutoff.
    """

    data_version: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerDataVersion],
        FieldMetadata(alias="dataVersion"),
        pydantic.Field(
            alias="dataVersion", description="Contains the tracking version of various data fields in CompositeDoc."
        ),
    ] = None
    """
    Contains the tracking version of various data fields in CompositeDoc.
    """

    doc: typing.Optional[GDocumentBase] = None
    doc_attachments: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="docAttachments"),
        pydantic.Field(
            alias="docAttachments",
            description="A generic container to hold document annotations and signals. For a full list of extensions live today, see go/wde.",
        ),
    ] = None
    """
    A generic container to hold document annotations and signals. For a full list of extensions live today, see go/wde.
    """

    doc_images: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageData]],
        FieldMetadata(alias="docImages"),
        pydantic.Field(
            alias="docImages",
            description='Info about "selected" images associated with the document for which we (already) have ImageData. For each image URL, some fixed number of documents are selected as web referrers for the image URL, and within those selected documents, we say the image is "selected". Within the remaining documents, we say the image is "rejected". Note that this distinction is slightly different from selected for indexing. Only images within doc_images where is_indexed_by_imagesearch is true will be selected for indexing. You can find the rejected images at composite_doc.doc_attachments().get(). You can find images that are selected, but for which we have no ImageData (yet) at composite_doc.image_indexing_info().selected_not_indexed_image_link()',
        ),
    ] = None
    """
    Info about "selected" images associated with the document for which we (already) have ImageData. For each image URL, some fixed number of documents are selected as web referrers for the image URL, and within those selected documents, we say the image is "selected". Within the remaining documents, we say the image is "rejected". Note that this distinction is slightly different from selected for indexing. Only images within doc_images where is_indexed_by_imagesearch is true will be selected for indexing. You can find the rejected images at composite_doc.doc_attachments().get(). You can find images that are selected, but for which we have no ImageData (yet) at composite_doc.image_indexing_info().selected_not_indexed_image_link()
    """

    doc_videos: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryVideoProperties]],
        FieldMetadata(alias="docVideos"),
        pydantic.Field(alias="docVideos", description="Info about videos embedded in the document."),
    ] = None
    """
    Info about videos embedded in the document.
    """

    docinfo_passthrough_attachments: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="docinfoPassthroughAttachments"),
        pydantic.Field(
            alias="docinfoPassthroughAttachments",
            description='This message set is used for data pushed into the index using the signals framework that is never to be used in Mustang or TG Continuum scoring/snippeting code. Any protocol buffer stored in this message set is automatically returned in a docinfo response - it ends up in the "info" message set in the WWWSnippetResponse, so it can be used in post-doc twiddlers and for display in GWS with no code changes in Mustang or Teragoogle.',
        ),
    ] = None
    """
    This message set is used for data pushed into the index using the signals framework that is never to be used in Mustang or TG Continuum scoring/snippeting code. Any protocol buffer stored in this message set is automatically returned in a docinfo response - it ends up in the "info" message set in the WWWSnippetResponse, so it can be used in post-doc twiddlers and for display in GWS with no code changes in Mustang or Teragoogle.
    """

    embedded_content_info: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentEmbeddedContentInfo],
        FieldMetadata(alias="embeddedContentInfo"),
        pydantic.Field(
            alias="embeddedContentInfo",
            description="Data produced by the embedded-content system. This is a thin message, containing only embedded_links_info data for the embedder and JavaScript/CSS embedded links (the embedded-content bigtable also contains snapshots, compressed document trees and all embedded link types). Provided using the index signal API.",
        ),
    ] = None
    """
    Data produced by the embedded-content system. This is a thin message, containing only embedded_links_info data for the embedder and JavaScript/CSS embedded links (the embedded-content bigtable also contains snapshots, compressed document trees and all embedded link types). Provided using the index signal API.
    """

    extradup: typing.Optional[typing.List[CompositeDocExtraDup]] = None
    forwardingdup: typing.Optional[typing.List[CompositeDocForwardingDup]] = None
    includedcontent: typing.Optional[typing.List[CompositeDocIncludedContent]] = None
    indexing_intermediate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="indexingIntermediate"),
        pydantic.Field(alias="indexingIntermediate", description="Serialized indexing intermediate data."),
    ] = None
    """
    Serialized indexing intermediate data.
    """

    indexinginfo: typing.Optional[CompositeDocIndexingInfo] = None
    label_data: typing_extensions.Annotated[
        typing.Optional[QualityLabelsGoogleLabelData],
        FieldMetadata(alias="labelData"),
        pydantic.Field(
            alias="labelData",
            description="This field associates a document to particular labels and assigns confidence values to them.",
        ),
    ] = None
    """
    This field associates a document to particular labels and assigns confidence values to them.
    """

    liveexperimentinfo: typing.Optional["CompositeDocLiveExperimentInfo"] = None
    localinfo: typing.Optional[LocalWwwInfo] = None
    localized_alternate_name: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingConverterLocalizedAlternateName]],
        FieldMetadata(alias="localizedAlternateName"),
        pydantic.Field(
            alias="localizedAlternateName",
            description="Localized alternate names are similar to alternate names, except that it is associated with a language different from its canonical. This is the subset of webmaster-provided localized alternate names being in the dup cluster of this document. Used during serving for swapping in the URL based on regional and language preferences of the user.",
        ),
    ] = None
    """
    Localized alternate names are similar to alternate names, except that it is associated with a language different from its canonical. This is the subset of webmaster-provided localized alternate names being in the dup cluster of this document. Used during serving for swapping in the URL based on regional and language preferences of the user.
    """

    localizedvariations: typing.Optional[CompositeDocLocalizedVariations] = None
    partial_update_info: typing_extensions.Annotated[
        typing.Optional[CompositeDocPartialUpdateInfo],
        FieldMetadata(alias="partialUpdateInfo"),
        pydantic.Field(alias="partialUpdateInfo", description="Only present in partial cdocs."),
    ] = None
    """
    Only present in partial cdocs.
    """

    per_doc_data: typing_extensions.Annotated[
        typing.Optional[PerDocData], FieldMetadata(alias="perDocData"), pydantic.Field(alias="perDocData")
    ] = None
    porninfo: typing.Optional[ClassifierPornDocumentData] = pydantic.Field(default=None)
    """
    Porn related data used for image and web search porn classification as well as for diagnostics purposes.
    """

    properties: typing.Optional[DocProperties] = None
    ptoken: typing.Optional[PtokenPToken] = pydantic.Field(default=None)
    """
    Contains information necessary to perform policy decision on the usage of the data assosiated with this cdoc.
    """

    qualitysignals: typing.Optional[CompositeDocQualitySignals] = None
    registrationinfo: typing.Optional[RegistrationInfo] = pydantic.Field(default=None)
    """
    Information about the most recent creation and expiration of this domain. It's extracted from domainedge signal.
    """

    richcontent_data: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRichContentData],
        FieldMetadata(alias="richcontentData"),
        pydantic.Field(
            alias="richcontentData",
            description="If present, indicates that some content was inserted, deleted, or replaced in the document's content (in CompositeDoc::doc::Content::Representation), and stores information about what was inserted, deleted, or replaced.",
        ),
    ] = None
    """
    If present, indicates that some content was inserted, deleted, or replaced in the document's content (in CompositeDoc::doc::Content::Representation), and stores information about what was inserted, deleted, or replaced.
    """

    richsnippet: typing.Optional[RichsnippetsPageMap] = pydantic.Field(default=None)
    """
    rich snippet extracted from the content of a document.
    """

    robotsinfolist: typing.Optional[CompositeDocRobotsInfoList] = None
    scaled_indy_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scaledIndyRank"),
        pydantic.Field(alias="scaledIndyRank", description="to copy to per-doc"),
    ] = None
    """
    to copy to per-doc
    """

    sitemap: typing.Optional[Sitemap] = pydantic.Field(default=None)
    """
    Sitelinks: a collection of interesting links a user might be interested in, given they are interested in this document. WARNING: this is different from the crawler Sitemaps (see SitemapsSignals in the attachments).
    """

    storage_row_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="storageRowTimestampMicros"),
        pydantic.Field(alias="storageRowTimestampMicros", description="Row timestamp in CDoc storage."),
    ] = None
    """
    Row timestamp in CDoc storage.
    """

    subindexid: typing.Optional[typing.List[CompositeDocSubindexidItem]] = None
    syntactic_date: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedSyntacticDate],
        FieldMetadata(alias="syntacticDate"),
        pydantic.Field(alias="syntacticDate"),
    ] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    WARNING!!! "url" field in CompositeDoc is optional, and is usually missing: e.g., Docjoin CompositeDoc's don't have CompositeDoc::url. has_url() checking is often useful. So don't rely on CompositeDoc::url unless you're sure otherwise. Usually you want to use CompositeDoc::doc::url instead.
    """

    urldate: typing.Optional[str] = pydantic.Field(default=None)
    """
    Date in the url extracted by quality/snippets/urldate/date-in-url.cc This is given as midnight GMT on the date in question.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_doc_live_experiment_info import CompositeDocLiveExperimentInfo
from .composite_doc_live_experiment_info_per_live_experiment_info import (
    CompositeDocLiveExperimentInfoPerLiveExperimentInfo,
)

update_forward_refs(
    CompositeDoc,
    CompositeDocLiveExperimentInfo=CompositeDocLiveExperimentInfo,
    CompositeDocLiveExperimentInfoPerLiveExperimentInfo=CompositeDocLiveExperimentInfoPerLiveExperimentInfo,
)
