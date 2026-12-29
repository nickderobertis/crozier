

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IndexAdvisorRow(UniversalBaseModel):
    collection_name: str
    column_name: typing.Optional[str] = None
    detail: str
    filter_key: typing.Optional[str] = None
    recommendation: str
    suggested_sql: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
