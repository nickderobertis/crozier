

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_stage_symbol import SignalStageSymbol


class SignalStage(UniversalBaseModel):
    """
    One link of the evaluated signal chain: ``x`` (target input), ``u = DPD(x)``
    (pre-distorted PA input) and ``y`` (PA output). ``simulated`` is True when a
    learned surrogate produced the signal; it is never inferred from the task.
    """

    artifact_id: typing.Optional[str] = None
    n_samples: typing.Optional[int] = None
    peak_abs: typing.Optional[float] = None
    rms: typing.Optional[float] = None
    role: str
    simulated: typing.Optional[bool] = None
    source: str
    symbol: SignalStageSymbol

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
