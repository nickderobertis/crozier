

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sweep_cell_status import SweepCellStatus


class SweepCell(UniversalBaseModel):
    attempts: typing.Optional[typing.List[str]] = None
    budget_samples: typing.Optional[int] = None
    cell_id: str
    condition_id: str
    config_sha256: typing.Optional[str] = None
    entry_id: str
    epochs: int
    reason: typing.Optional[str] = None
    run_id: typing.Optional[str] = None
    seed: int
    status: typing.Optional[SweepCellStatus] = None
    task: str
    train_samples: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
