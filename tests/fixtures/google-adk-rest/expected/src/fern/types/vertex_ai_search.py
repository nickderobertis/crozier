

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vertex_ai_search_data_store_spec import VertexAiSearchDataStoreSpec


class VertexAiSearch(UniversalBaseModel):
    """
    Retrieve from Vertex AI Search datastore or engine for grounding.

    datastore and engine are mutually exclusive. See
    https://cloud.google.com/products/agent-builder. This data type is not
    supported in Gemini API.
    """

    data_store_specs: typing_extensions.Annotated[
        typing.Optional[typing.List[VertexAiSearchDataStoreSpec]],
        FieldMetadata(alias="dataStoreSpecs"),
        pydantic.Field(
            alias="dataStoreSpecs",
            description="Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. It should only be set if engine is used.",
        ),
    ] = None
    """
    Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. It should only be set if engine is used.
    """

    datastore: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Fully-qualified Vertex AI Search data store resource ID. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
    """

    engine: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Fully-qualified Vertex AI Search engine resource ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`
    """

    filter: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Filter strings to be passed to the search API.
    """

    max_results: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxResults"),
        pydantic.Field(
            alias="maxResults",
            description="Optional. Number of search results to return per query. The default value is 10. The maximumm allowed value is 10.",
        ),
    ] = None
    """
    Optional. Number of search results to return per query. The default value is 10. The maximumm allowed value is 10.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
