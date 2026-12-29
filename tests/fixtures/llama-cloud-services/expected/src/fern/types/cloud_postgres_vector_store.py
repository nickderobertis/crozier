

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pg_vector_hnsw_settings import PgVectorHnswSettings


class CloudPostgresVectorStore(UniversalBaseModel):
    supports_nested_metadata_filters: typing.Optional[bool] = None
    database: str
    host: str
    password: str
    port: int
    user: str
    table_name: str
    schema_name: str
    embed_dim: int
    hybrid_search: typing.Optional[bool] = None
    perform_setup: typing.Optional[bool] = None
    hnsw_settings: typing.Optional[PgVectorHnswSettings] = pydantic.Field(default=None)
    """
    HNSW settings for PGVector index. Set to null to disable HNSW indexing in favor of a brute force indexing/exact search strategy instead.
    """

    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
