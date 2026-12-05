

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vector_store_file_object_chunking_strategy import VectorStoreFileObjectChunkingStrategy
from .vector_store_file_object_last_error import VectorStoreFileObjectLastError
from .vector_store_file_object_object import VectorStoreFileObjectObject
from .vector_store_file_object_status import VectorStoreFileObjectStatus


class VectorStoreFileObject(UniversalBaseModel):
    """
    A list of files attached to a vector store.
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: VectorStoreFileObjectObject = pydantic.Field()
    """
    The object type, which is always `vector_store.file`.
    """

    usage_bytes: int = pydantic.Field()
    """
    The total vector store usage in bytes. Note that this may be different from the original file size.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the vector store file was created.
    """

    vector_store_id: str = pydantic.Field()
    """
    The ID of the [vector store](/docs/api-reference/vector-stores/object) that the [File](/docs/api-reference/files) is attached to.
    """

    status: VectorStoreFileObjectStatus = pydantic.Field()
    """
    The status of the vector store file, which can be either `in_progress`, `completed`, `cancelled`, or `failed`. The status `completed` indicates that the vector store file is ready for use.
    """

    last_error: typing.Optional[VectorStoreFileObjectLastError] = pydantic.Field(default=None)
    """
    The last error associated with this vector store file. Will be `null` if there are no errors.
    """

    chunking_strategy: typing.Optional[VectorStoreFileObjectChunkingStrategy] = pydantic.Field(default=None)
    """
    The strategy used to chunk the file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
