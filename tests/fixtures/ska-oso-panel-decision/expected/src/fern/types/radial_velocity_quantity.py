

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .radial_velocity_quantity_unit import RadialVelocityQuantityUnit


class RadialVelocityQuantity(UniversalBaseModel):
    value: float
    unit: typing.Optional[RadialVelocityQuantityUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
