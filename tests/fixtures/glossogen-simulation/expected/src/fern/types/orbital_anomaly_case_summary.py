

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .orbital_anomaly_case_stage_dto import OrbitalAnomalyCaseStageDto


class OrbitalAnomalyCaseSummary(UniversalBaseModel):
    """
    Per-round anomaly metadata for the round-timeline modal.

    One entry per round, mirroring the ``OrbitalAnomalyCaseStarted`` event.
    ``variant_index`` is the per-round secret variant selection.
    """

    round_number: int
    case_number: int
    variant_index: int
    time_budget_seconds: int
    stages: typing.List[OrbitalAnomalyCaseStageDto]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
