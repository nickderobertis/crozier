

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metric_stats import MetricStats


class SweepAggregate(UniversalBaseModel):
    budget_samples: typing.Optional[int] = None
    condition_id: str
    entry_id: str
    metrics: typing.Dict[str, MetricStats]
    n_requested_seeds: int
    n_succeeded: int
    run_ids: typing.List[str]
    task: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
