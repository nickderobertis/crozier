

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeletionPlan(UniversalBaseModel):
    drop_owned_indexes: typing.List[str]
    pgcontext_collection: str
    preserve_indexes: typing.List[str]
    preserve_source_columns: typing.List[str]
    preserve_source_table: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
