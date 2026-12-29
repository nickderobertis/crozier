

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cell_aggregate_task import CellAggregateTask
from .metric_stats import MetricStats


class CellAggregate(UniversalBaseModel):
    budget_samples: typing.Optional[int] = None
    condition_id: str
    entry_id: str
    mean_wall_clock_s: typing.Optional[float] = None
    metrics: typing.Optional[typing.Dict[str, MetricStats]] = None
    n_failed: int
    n_ok: int
    n_seeds: int
    new_samples: int
    target_reached_fraction: typing.Optional[float] = None
    task: CellAggregateTask

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
