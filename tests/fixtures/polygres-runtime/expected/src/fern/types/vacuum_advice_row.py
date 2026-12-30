

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VacuumAdviceRow(UniversalBaseModel):
    access_method: str
    dead_table_tuples: int
    estimated_index_tuples: int
    index_name: str
    index_pages: int
    index_schema: str
    status: str
    table_name: str
    table_schema: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
