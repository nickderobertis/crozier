

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_calculation_response_results_value import BatchCalculationResponseResultsValue


class BatchCalculationResponse(UniversalBaseModel):
    results: typing.Dict[str, BatchCalculationResponseResultsValue]
    duration_ms: float = pydantic.Field()
    """
    Duration in milliseconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
