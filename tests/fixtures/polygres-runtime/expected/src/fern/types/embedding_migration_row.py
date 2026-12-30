

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EmbeddingMigrationRow(UniversalBaseModel):
    collection_name: str
    migration_id: int
    processed_points: int
    source_model: str
    source_version: str
    status: str
    target_model: str
    target_version: str
    total_points: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
