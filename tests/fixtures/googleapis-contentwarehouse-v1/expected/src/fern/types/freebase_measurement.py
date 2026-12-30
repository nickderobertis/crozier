

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .freebase_measurement_unit import FreebaseMeasurementUnit


class FreebaseMeasurement(UniversalBaseModel):
    """
    Represents a measurements, which is one of the possible Value types. A measurement value like "5.2 meter^2 / second" would be represented as: magnitude: 5.2 unit { unit_mid: "/m/mid_for_meter" power: 2 } unit { unit_mid: "/m/mid_for_second" power: -1 }
    """

    magnitude: typing.Optional[float] = None
    unit: typing.Optional[typing.List[FreebaseMeasurementUnit]] = pydantic.Field(default=None)
    """
    Repeated units are interpreted as a product. i.e. (meter ^ 1) * (second ^ -2)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
