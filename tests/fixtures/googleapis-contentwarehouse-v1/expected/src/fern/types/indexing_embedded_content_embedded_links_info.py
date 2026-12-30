

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_embedded_content_embedder_info import IndexingEmbeddedContentEmbedderInfo
from .indexing_embedded_content_link_info import IndexingEmbeddedContentLinkInfo
from .indexing_embedded_content_page_size_info import IndexingEmbeddedContentPageSizeInfo


class IndexingEmbeddedContentEmbeddedLinksInfo(UniversalBaseModel):
    embedder_info: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentEmbedderInfo],
        FieldMetadata(alias="embedderInfo"),
        pydantic.Field(
            alias="embedderInfo",
            description="This field is optional only because we're adding it late and want to support records written before that. For newly produced records, this field should always be set.",
        ),
    ] = None
    """
    This field is optional only because we're adding it late and want to support records written before that. For newly produced records, this field should always be set.
    """

    link: typing.Optional[typing.List[IndexingEmbeddedContentLinkInfo]] = None
    page_size_info: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentPageSizeInfo],
        FieldMetadata(alias="pageSizeInfo"),
        pydantic.Field(alias="pageSizeInfo", description="Page download size."),
    ] = None
    """
    Page download size.
    """

    sum_http_response_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sumHttpResponseLength"),
        pydantic.Field(
            alias="sumHttpResponseLength",
            description="This field is the sum of http_response_length for the embedder and all embedded resources. This is expected to be set only in the docjoins, not in the pinax tables or the exported bigtable.",
        ),
    ] = None
    """
    This field is the sum of http_response_length for the embedder and all embedded resources. This is expected to be set only in the docjoins, not in the pinax tables or the exported bigtable.
    """

    uncrawled_link_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="uncrawledLinkUrl"),
        pydantic.Field(alias="uncrawledLinkUrl"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
