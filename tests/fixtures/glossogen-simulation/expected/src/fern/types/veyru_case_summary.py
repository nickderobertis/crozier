

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .veyru_case_stage_dto import VeyruCaseStageDto
from .veyru_stellar_reading_dto import VeyruStellarReadingDto


class VeyruCaseSummary(UniversalBaseModel):
    """
    Per-round Veyru case metadata used by the round timeline modal.

    One entry per round. Mirrors the ``VeyruCaseStarted`` event emitted
    at each round start.
    """

    round_number: int
    case_number: int
    failure_name: str
    time_budget_seconds: int
    stages: typing.List[VeyruCaseStageDto]
    stellar_reading: VeyruStellarReadingDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
