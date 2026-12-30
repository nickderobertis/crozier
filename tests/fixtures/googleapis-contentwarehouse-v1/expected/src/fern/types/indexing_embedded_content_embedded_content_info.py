

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_image import HtmlrenderWebkitHeadlessProtoImage
from .htmlrender_webkit_headless_proto_referenced_resource import HtmlrenderWebkitHeadlessProtoReferencedResource
from .htmlrender_webkit_headless_proto_render_response import HtmlrenderWebkitHeadlessProtoRenderResponse
from .indexing_converter_raw_redirect_info import IndexingConverterRawRedirectInfo
from .indexing_converter_rich_content_data import IndexingConverterRichContentData
from .indexing_embedded_content_embedded_links_info import IndexingEmbeddedContentEmbeddedLinksInfo
from .indexing_embedded_content_rendering_output_metadata import IndexingEmbeddedContentRenderingOutputMetadata
from .snapshot_snapshot_metadata import SnapshotSnapshotMetadata


class IndexingEmbeddedContentEmbeddedContentInfo(UniversalBaseModel):
    """
    This protobuf is used (1) To pass data between EmbeddedExporter and the publisher, and (2) As a member of CompositeDoc, to stick embedded content output into the docjoins. Next tag available: 21
    """

    compressed_document_trees: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="compressedDocumentTrees"),
        pydantic.Field(
            alias="compressedDocumentTrees",
            description="The document's DOM and render tree produced by WebKit as a side effect of rendering the page. It might be compressed or not. Thus, use indexing::embedded_content::UncompressWebkitDocument to decode it.",
        ),
    ] = None
    """
    The document's DOM and render tree produced by WebKit as a side effect of rendering the page. It might be compressed or not. Thus, use indexing::embedded_content::UncompressWebkitDocument to decode it.
    """

    converted_contents: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="convertedContents"),
        pydantic.Field(
            alias="convertedContents",
            description="The converted contents, as produced by the same DocumentUpdater transaction that generated the render tree. Useful whenever one of our users wants to experiment with deriving an annotation from the render tree.",
        ),
    ] = None
    """
    The converted contents, as produced by the same DocumentUpdater transaction that generated the render tree. Useful whenever one of our users wants to experiment with deriving an annotation from the render tree.
    """

    embedded_links_info: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentEmbeddedLinksInfo],
        FieldMetadata(alias="embeddedLinksInfo"),
        pydantic.Field(
            alias="embeddedLinksInfo",
            description="Information about all external resources needed to render this page, a.k.a. embedded links. This includes .css files, images embedded in a page, external javascripts, iframes etc.",
        ),
    ] = None
    """
    Information about all external resources needed to render this page, a.k.a. embedded links. This includes .css files, images embedded in a page, external javascripts, iframes etc.
    """

    headless_response: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRenderResponse],
        FieldMetadata(alias="headlessResponse"),
        pydantic.Field(alias="headlessResponse", description="The headless response for rendering the document."),
    ] = None
    """
    The headless response for rendering the document.
    """

    is_alternate_snapshot: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAlternateSnapshot"),
        pydantic.Field(
            alias="isAlternateSnapshot",
            description="Indicate if the snapshot is generated from alternate snapshot. If true, the snapshot will be exported even if the snapshot quality score is low.",
        ),
    ] = None
    """
    Indicate if the snapshot is generated from alternate snapshot. If true, the snapshot will be exported even if the snapshot quality score is low.
    """

    original_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originalEncoding"),
        pydantic.Field(
            alias="originalEncoding",
            description='The original encoding of the content crawled from trawler. It\'s the value of enum i18n::encodings::encoding. We put a int32 here instead of encoding proto to maintain the compatibility of "py_api_version = 1"',
        ),
    ] = None
    """
    The original encoding of the content crawled from trawler. It's the value of enum i18n::encodings::encoding. We put a int32 here instead of encoding proto to maintain the compatibility of "py_api_version = 1"
    """

    raw_redirect_info: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRawRedirectInfo],
        FieldMetadata(alias="rawRedirectInfo"),
        pydantic.Field(
            alias="rawRedirectInfo",
            description="*** DEPRECATED *** This field is only populated in fresh_doc which is shutting down.",
        ),
    ] = None
    """
    *** DEPRECATED *** This field is only populated in fresh_doc which is shutting down.
    """

    referenced_resource: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoReferencedResource]],
        FieldMetadata(alias="referencedResource"),
        pydantic.Field(
            alias="referencedResource",
            description="Information about all external resources used to render this page, a.k.a. embedded links. This includes .css files, images embedded in a page, external javascripts, iframes etc.",
        ),
    ] = None
    """
    Information about all external resources used to render this page, a.k.a. embedded links. This includes .css files, images embedded in a page, external javascripts, iframes etc.
    """

    rendered_snapshot: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoImage],
        FieldMetadata(alias="renderedSnapshot"),
        pydantic.Field(alias="renderedSnapshot", description="Only exist in dry run mode."),
    ] = None
    """
    Only exist in dry run mode.
    """

    rendered_snapshot_image: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderedSnapshotImage"),
        pydantic.Field(
            alias="renderedSnapshotImage",
            description="Snapshot image of a rendered html document (possibly encoded as png, jpeg, or webp).",
        ),
    ] = None
    """
    Snapshot image of a rendered html document (possibly encoded as png, jpeg, or webp).
    """

    rendered_snapshot_metadata: typing_extensions.Annotated[
        typing.Optional[SnapshotSnapshotMetadata],
        FieldMetadata(alias="renderedSnapshotMetadata"),
        pydantic.Field(
            alias="renderedSnapshotMetadata",
            description="A collection of values which are needed by the users of the Kodachrome bigtable.",
        ),
    ] = None
    """
    A collection of values which are needed by the users of the Kodachrome bigtable.
    """

    rendered_snapshot_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="renderedSnapshotQualityScore"),
        pydantic.Field(
            alias="renderedSnapshotQualityScore",
            description="The quality of the image, 0.0 is the worst, 1.0 is the best. If all dependencies are successfully crawled, the quality should be 1.0. If one or more of the dependencies are unknown, the quality will be lower.",
        ),
    ] = None
    """
    The quality of the image, 0.0 is the worst, 1.0 is the best. If all dependencies are successfully crawled, the quality should be 1.0. If one or more of the dependencies are unknown, the quality will be lower.
    """

    rendering_output_metadata: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderingOutputMetadata],
        FieldMetadata(alias="renderingOutputMetadata"),
        pydantic.Field(alias="renderingOutputMetadata"),
    ] = None
    richcontent_data: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRichContentData],
        FieldMetadata(alias="richcontentData"),
        pydantic.Field(
            alias="richcontentData",
            description="The rich content data to recover the original contents from the converted_contents. Useful for offline content analysis.",
        ),
    ] = None
    """
    The rich content data to recover the original contents from the converted_contents. Useful for offline content analysis.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(IndexingEmbeddedContentEmbeddedContentInfo)
