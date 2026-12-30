

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .history_point_split import HistoryPointSplit


class HistoryPoint(UniversalBaseModel):
    """
    One split's metrics after one epoch, read from the run's history log (same shape as ``metric`` events).
    """

    epoch: int
    split: HistoryPointSplit
    train_loss: typing.Optional[float] = None
    values: typing.Optional[typing.Dict[str, float]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
