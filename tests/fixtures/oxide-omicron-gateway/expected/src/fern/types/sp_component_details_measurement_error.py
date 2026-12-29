

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .measurement_error_code import MeasurementErrorCode
from .measurement_kind import MeasurementKind


class SpComponentDetailsMeasurementError(UniversalBaseModel):
    error: MeasurementErrorCode
    kind: MeasurementKind
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
