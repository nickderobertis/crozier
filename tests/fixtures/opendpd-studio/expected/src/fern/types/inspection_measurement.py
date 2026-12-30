

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inspection_reading import InspectionReading


class InspectionMeasurement(UniversalBaseModel):
    input: typing.Optional[InspectionReading] = None
    label: str
    method: str
    name: str
    output: InspectionReading
    unit: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
