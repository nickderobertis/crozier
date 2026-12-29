

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_collection_point_reconciliation_status import ContextCollectionPointReconciliationStatus
from .context_collection_status import ContextCollectionStatus
from .context_collection_vector import ContextCollectionVector
from .context_source_mode import ContextSourceMode
from .polygres_lib_context_models_error_body import PolygresLibContextModelsErrorBody


class ContextCollection(UniversalBaseModel):
    created_at: dt.datetime
    default_vector_name: str
    filter_columns: typing.List[str]
    id: str
    is_default: bool
    jsonb_filter_paths: typing.List[typing.Dict[str, typing.Any]]
    last_error: typing.Optional[PolygresLibContextModelsErrorBody] = None
    last_error_code: typing.Optional[str] = None
    last_error_stage: typing.Optional[str] = None
    last_reconciled_at: typing.Optional[dt.datetime] = None
    mapped_point_count: typing.Optional[int] = None
    max_search_limit: int
    name: str
    owns_source_table: bool
    point_reconciliation_status: ContextCollectionPointReconciliationStatus
    project_id: str
    result_columns: typing.List[str]
    schema_name: str
    source_key_column: str
    source_key_type: str
    source_mode: ContextSourceMode
    status: ContextCollectionStatus
    table_name: str
    text_column: typing.Optional[str] = None
    updated_at: dt.datetime
    vectors: typing.List[ContextCollectionVector]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
