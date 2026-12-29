

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sweep_aggregate import SweepAggregate


class SweepReport(UniversalBaseModel):
    aggregates: typing.List[SweepAggregate]
    plan_sha256: str
    profile_id: str
    result_hashes: typing.Dict[str, typing.Any]
    sweep_id: str
    warnings: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
