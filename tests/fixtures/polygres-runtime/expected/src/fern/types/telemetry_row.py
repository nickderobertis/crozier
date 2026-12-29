

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TelemetryRow(UniversalBaseModel):
    active_points: int
    collection_name: str
    deleted_points: int
    filter_fields: int
    has_source_table: bool
    hnsw_indexes: int
    registered_vectors: int
    source_table_exists: bool
    status: str
    table_name: typing.Optional[str] = None
    table_schema: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
