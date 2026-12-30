

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capabilities_response_contract_version import CapabilitiesResponseContractVersion
from .capabilities_response_product_status import CapabilitiesResponseProductStatus
from .hnsw_record_limits import HnswRecordLimits
from .pg_context_compatibility_capabilities import PgContextCompatibilityCapabilities
from .runtime_capabilities import RuntimeCapabilities


class CapabilitiesResponse(UniversalBaseModel):
    contract_version: CapabilitiesResponseContractVersion
    count: bool
    count_blocker: typing.Optional[str] = None
    count_blocker_message: typing.Optional[str] = None
    dense_search: bool
    dense_search_blocker: typing.Optional[str] = None
    dense_search_blocker_message: typing.Optional[str] = None
    facets: bool
    facets_blocker: typing.Optional[str] = None
    facets_blocker_message: typing.Optional[str] = None
    graph_first: bool
    graph_first_blocker: typing.Optional[str] = None
    graph_first_blocker_message: typing.Optional[str] = None
    grouped_search: bool
    grouped_search_blocker: typing.Optional[str] = None
    grouped_search_blocker_message: typing.Optional[str] = None
    hnsw_record_limits: typing.Optional[HnswRecordLimits] = None
    joint: bool
    joint_blocker: typing.Optional[str] = None
    joint_blocker_message: typing.Optional[str] = None
    max_context_limit: int
    max_dimensions: int
    max_filter_bytes: int
    max_filter_depth: int
    max_filter_nodes: int
    max_filter_values: int
    max_graph_depth: int
    max_graph_limit: int
    max_joint_seed_limit: int
    max_joint_traversal_limit: int
    max_point_keys_per_operation: int
    max_reconcile_point_keys: int
    max_relationship_types: int
    max_result_columns: int
    max_search_limit: int
    max_values_per_match: int
    pgcontext_compatibility: PgContextCompatibilityCapabilities
    point_scroll: bool
    point_scroll_blocker: typing.Optional[str] = None
    point_scroll_blocker_message: typing.Optional[str] = None
    product_status: CapabilitiesResponseProductStatus
    query_embedding_generation: typing.Optional[bool] = None
    rank_fusion: bool
    rank_fusion_blocker: typing.Optional[str] = None
    rank_fusion_blocker_message: typing.Optional[str] = None
    ranked_search_cursor: bool
    recall_check: bool
    recall_check_blocker: typing.Optional[str] = None
    recall_check_blocker_message: typing.Optional[str] = None
    request_id: str
    runtime: RuntimeCapabilities
    setup: bool
    setup_blocker: typing.Optional[str] = None
    setup_blocker_message: typing.Optional[str] = None
    text_hybrid: bool
    text_hybrid_blocker: typing.Optional[str] = None
    text_hybrid_blocker_message: typing.Optional[str] = None
    vector_first: bool
    vector_first_blocker: typing.Optional[str] = None
    vector_first_blocker_message: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
