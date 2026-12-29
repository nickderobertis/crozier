

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .angle_units import AngleUnits
from .coordinates_offset import CoordinatesOffset


class PointedMosaicParameters(UniversalBaseModel):
    """
    PointedMosaicParameters defines the properties for an observing pattern
    consisting of a single receptor pointing with n optional offsets from
    the reference position.
    """

    offsets: typing.Optional[typing.List[CoordinatesOffset]] = None
    units: AngleUnits

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
