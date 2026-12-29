

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoundObservation(UniversalBaseModel):
    """
    One round's structured contribution to a Measurement.

    A metric only emits a RoundObservation for rounds it has something to
    say about. Pure metrics (perplexity, mlu) emit one per round with
    messages; flag-style metrics (neologism, round_ended_idle) emit one
    per round where the phenomenon fired.
    """

    round_number: int
    value: float
    note: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
