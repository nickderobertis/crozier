

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_cell_status import AdaptationCellStatus
from .adaptation_cell_task import AdaptationCellTask


class AdaptationCell(UniversalBaseModel):
    """
    One (entry, task, condition, budget, seed): a run and what it produced, or why there is no number.
    """

    budget_samples: typing.Optional[int] = None
    checkpoint_sha256: typing.Optional[str] = None
    condition_id: str
    config_sha256: typing.Optional[str] = None
    entry_id: str
    failure: typing.Optional[str] = None
    metrics: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None
    new_samples: int
    reached_target: typing.Optional[bool] = None
    run_id: typing.Optional[str] = None
    seed: int
    status: AdaptationCellStatus
    task: AdaptationCellTask
    wall_clock_s: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
