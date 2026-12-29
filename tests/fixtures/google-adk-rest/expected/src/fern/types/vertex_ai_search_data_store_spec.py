

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VertexAiSearchDataStoreSpec(UniversalBaseModel):
    """
    Define data stores within engine to filter on in a search call and configurations for those data stores.

    For more information, see
    https://cloud.google.com/generative-ai-app-builder/docs/reference/rpc/google.cloud.discoveryengine.v1#datastorespec.
    This data type is not supported in Gemini API.
    """

    data_store: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataStore"),
        pydantic.Field(
            alias="dataStore",
            description="Full resource name of DataStore, such as Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`",
        ),
    ] = None
    """
    Full resource name of DataStore, such as Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
    """

    filter: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Filter specification to filter documents in the data store specified by data_store field. For more information on filtering, see [Filtering](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
