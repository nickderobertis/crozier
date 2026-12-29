

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .eval_cost_response import EvalCostResponse
from .measurement_response import MeasurementResponse


class EvalReportResponse(UniversalBaseModel):
    """
    Evaluation report for the run detail endpoint.
    """

    measurements: typing.List[MeasurementResponse]
    evaluation_cost: typing.Optional[EvalCostResponse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
