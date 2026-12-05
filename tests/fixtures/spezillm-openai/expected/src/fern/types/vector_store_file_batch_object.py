

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vector_store_file_batch_object_file_counts import VectorStoreFileBatchObjectFileCounts
from .vector_store_file_batch_object_object import VectorStoreFileBatchObjectObject
from .vector_store_file_batch_object_status import VectorStoreFileBatchObjectStatus


class VectorStoreFileBatchObject(UniversalBaseModel):
    """
    A batch of files attached to a vector store.
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: VectorStoreFileBatchObjectObject = pydantic.Field()
    """
    The object type, which is always `vector_store.file_batch`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the vector store files batch was created.
    """

    vector_store_id: str = pydantic.Field()
    """
    The ID of the [vector store](/docs/api-reference/vector-stores/object) that the [File](/docs/api-reference/files) is attached to.
    """

    status: VectorStoreFileBatchObjectStatus = pydantic.Field()
    """
    The status of the vector store files batch, which can be either `in_progress`, `completed`, `cancelled` or `failed`.
    """

    file_counts: VectorStoreFileBatchObjectFileCounts

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
