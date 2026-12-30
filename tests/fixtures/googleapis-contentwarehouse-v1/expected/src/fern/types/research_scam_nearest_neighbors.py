

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_generic_feature_vector import ResearchScamGenericFeatureVector
from .research_scam_nearest_neighbors_neighbor import ResearchScamNearestNeighborsNeighbor
from .research_scam_neighbor_selection_override import ResearchScamNeighborSelectionOverride


class ResearchScamNearestNeighbors(UniversalBaseModel):
    """
    All nearest neighbors for one data point. Last tag used: 5
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data point for which we computed nearest neighbors. This field is set based on the data_id_str field in the QueryRequest GFV (or SSTable key if data_id_str is not present), and thus can be arbitrary data, e.g. docid, URL, query string.
    """

    metadata: typing.Optional[str] = pydantic.Field(default=None)
    """
    Metadata about the query. This field is populated if and only if: 1) ScaM is running in offline query-database or online mode and; 2) The metadata is directly fetched from the userinfo field inside GFV and; 3) MetadataConfig.userinfo.set_user_info_for_query is set to true. The field name is kept as "metadata" for consistency with neighbors.
    """

    neighbor: typing.Optional[typing.List[ResearchScamNearestNeighborsNeighbor]] = pydantic.Field(default=None)
    """
    All its neighbors.
    """

    neighbor_selection_override: typing_extensions.Annotated[
        typing.Optional[ResearchScamNeighborSelectionOverride],
        FieldMetadata(alias="neighborSelectionOverride"),
        pydantic.Field(
            alias="neighborSelectionOverride",
            description="Propagate neighbor selection override information during offline search.",
        ),
    ] = None
    """
    Propagate neighbor selection override information during offline search.
    """

    query: typing.Optional[ResearchScamGenericFeatureVector] = pydantic.Field(default=None)
    """
    The query vector for which we computed nearest neighbors.
    """

    retrieved_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="retrievedVersion"),
        pydantic.Field(
            alias="retrievedVersion",
            description="The version ID of the server that responded to this query, if one was specified. This field is not populated for offline (i.e. Flume rather than RPC) search.",
        ),
    ] = None
    """
    The version ID of the server that responded to this query, if one was specified. This field is not populated for offline (i.e. Flume rather than RPC) search.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
