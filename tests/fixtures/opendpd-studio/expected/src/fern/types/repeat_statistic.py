

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repeat_statistic_role import RepeatStatisticRole


class RepeatStatistic(UniversalBaseModel):
    ci95: typing.Optional[typing.List[float]] = None
    first_to_last_drift: typing.Optional[float] = None
    mean: typing.Optional[float] = None
    median: typing.Optional[float] = None
    method: str
    metric: str
    n_independent_captures: int
    n_seeds: typing.Optional[int] = None
    role: RepeatStatisticRole
    sample_std: typing.Optional[float] = None
    unit: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
