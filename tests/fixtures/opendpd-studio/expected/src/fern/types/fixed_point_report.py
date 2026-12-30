

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .measured_execution import MeasuredExecution
from .metric_delta import MetricDelta
from .resource_estimate import ResourceEstimate


class FixedPointReport(UniversalBaseModel):
    """
    Every number labelled by how it was obtained; the labels never mix.
    """

    execution_assumptions: typing.List[str]
    measured_execution: typing.Optional[MeasuredExecution] = None
    measured_power: typing.Optional[str] = None
    metric_profile_id: str
    quality_loss: typing.List[MetricDelta]
    resources: ResourceEstimate
    synthesis_estimate: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
