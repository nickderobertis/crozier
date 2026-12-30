

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FileSearch(UniversalBaseModel):
    """
    The FileSearch tool that retrieves knowledge from Semantic Retrieval corpora.

    Files are imported to Semantic Retrieval corpora using the ImportFile API.
    This data type is not supported in Vertex AI.
    """

    file_search_store_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fileSearchStoreNames"),
        pydantic.Field(
            alias="fileSearchStoreNames",
            description="Required. The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123`",
        ),
    ] = None
    """
    Required. The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123`
    """

    top_k: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topK"),
        pydantic.Field(alias="topK", description="Optional. The number of semantic retrieval chunks to retrieve."),
    ] = None
    """
    Optional. The number of semantic retrieval chunks to retrieve.
    """

    metadata_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metadataFilter"),
        pydantic.Field(
            alias="metadataFilter",
            description="Optional. Metadata filter to apply to the semantic retrieval documents and chunks.",
        ),
    ] = None
    """
    Optional. Metadata filter to apply to the semantic retrieval documents and chunks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
