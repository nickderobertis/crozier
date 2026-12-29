

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QueryExplainRow(UniversalBaseModel):
    branch: typing.Optional[str] = None
    candidate_budget: typing.Optional[int] = None
    detail: str
    estimated_candidates: typing.Optional[int] = None
    stage: str
    status: str
    strategy: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
