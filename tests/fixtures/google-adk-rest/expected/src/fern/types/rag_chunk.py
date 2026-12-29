

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rag_chunk_page_span import RagChunkPageSpan


class RagChunk(UniversalBaseModel):
    """
    A RagChunk includes the content of a chunk of a RagFile, and associated metadata.

    This data type is not supported in Gemini API.
    """

    page_span: typing_extensions.Annotated[
        typing.Optional[RagChunkPageSpan],
        FieldMetadata(alias="pageSpan"),
        pydantic.Field(
            alias="pageSpan", description="If populated, represents where the chunk starts and ends in the document."
        ),
    ] = None
    """
    If populated, represents where the chunk starts and ends in the document.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the chunk.
    """

    chunk_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chunkId"),
        pydantic.Field(alias="chunkId", description="The ID of the chunk."),
    ] = None
    """
    The ID of the chunk.
    """

    file_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileId"),
        pydantic.Field(alias="fileId", description="The ID of the file that the chunk belongs to."),
    ] = None
    """
    The ID of the file that the chunk belongs to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
