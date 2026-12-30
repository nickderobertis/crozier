

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_content_range_info import TrawlerContentRangeInfo


class TrawlerFetchReplyDataPartialResponse(UniversalBaseModel):
    """
    ---------------------------------------------------------------------- PartialResponse is used with streaming responses in LargeFileFetchAdapter. Rather than fitting entirely in a single FetchReply, there is a series of FetchReplies until IsFinalResponse. Each group of responses will have a unique FetchID to link them.
    """

    body_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BodyLocation"),
        pydantic.Field(
            alias="BodyLocation",
            description="If set, indicates where the fetched body is, e.g. a CNS file path. FetchReply.Body should be empty in this case. In the case where client does not support streaming but the content is too large to be accumulated in memory, we keep writing the streaming chunks to some storage unit and notify client when it is done.",
        ),
    ] = None
    """
    If set, indicates where the fetched body is, e.g. a CNS file path. FetchReply.Body should be empty in this case. In the case where client does not support streaming but the content is too large to be accumulated in memory, we keep writing the streaming chunks to some storage unit and notify client when it is done.
    """

    chunk_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ChunkNumber"),
        pydantic.Field(alias="ChunkNumber", description="Fetch number in this series of fetches"),
    ] = None
    """
    Fetch number in this series of fetches
    """

    content_range: typing_extensions.Annotated[
        typing.Optional[TrawlerContentRangeInfo],
        FieldMetadata(alias="ContentRange"),
        pydantic.Field(alias="ContentRange", description="If there is a Content-Range header, the ranges in it"),
    ] = None
    """
    If there is a Content-Range header, the ranges in it
    """

    e_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ETag"),
        pydantic.Field(alias="ETag", description="Any ETag seen in the headers"),
    ] = None
    """
    Any ETag seen in the headers
    """

    fetch_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FetchID"),
        pydantic.Field(alias="FetchID", description="ID which links all partial fetches for this url"),
    ] = None
    """
    ID which links all partial fetches for this url
    """

    is_final_response: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsFinalResponse"),
        pydantic.Field(alias="IsFinalResponse", description="Is this the final response for this fetch?"),
    ] = None
    """
    Is this the final response for this fetch?
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
