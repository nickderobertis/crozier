

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_plan import AdaptationPlan
from .experiment_config import ExperimentConfig
from .sweep_cell import SweepCell
from .sweep_draft import SweepDraft


class SweepPreview(UniversalBaseModel):
    adaptation: typing.Optional[AdaptationPlan] = None
    cells: typing.List[SweepCell]
    draft: SweepDraft
    errors: typing.Optional[typing.List[str]] = None
    evaluation_runs: int
    plan_sha256: str
    sample_epochs: typing.Optional[int] = None
    source_hashes: typing.Dict[str, str]
    templates: typing.Dict[str, ExperimentConfig]
    training_runs: int
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
