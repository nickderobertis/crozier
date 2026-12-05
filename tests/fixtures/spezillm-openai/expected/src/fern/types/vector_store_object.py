

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .vector_store_expiration_after import VectorStoreExpirationAfter
from .vector_store_object_file_counts import VectorStoreObjectFileCounts
from .vector_store_object_object import VectorStoreObjectObject
from .vector_store_object_status import VectorStoreObjectStatus


class VectorStoreObject(UniversalBaseModel):
    """
    A vector store is a collection of processed files can be used by the `file_search` tool.
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: VectorStoreObjectObject = pydantic.Field()
    """
    The object type, which is always `vector_store`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the vector store was created.
    """

    name: str = pydantic.Field()
    """
    The name of the vector store.
    """

    usage_bytes: int = pydantic.Field()
    """
    The total number of bytes used by the files in the vector store.
    """

    file_counts: VectorStoreObjectFileCounts
    status: VectorStoreObjectStatus = pydantic.Field()
    """
    The status of the vector store, which can be either `expired`, `in_progress`, or `completed`. A status of `completed` indicates that the vector store is ready for use.
    """

    expires_after: typing.Optional[VectorStoreExpirationAfter] = None
    expires_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the vector store will expire.
    """

    last_active_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the vector store was last active.
    """

    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
