

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pointing_pattern import PointingPattern
from .radial_velocity import RadialVelocity
from .target_reference_coordinate import TargetReferenceCoordinate
from .tied_array_beams import TiedArrayBeams


class Target(UniversalBaseModel):
    """
    Target represents the receptor pointing for an SKA observation, consisting
    of a reference position and a pointing pattern to be used when observing
    the target.

    Default pointing patterns and equatorial coordinates will be set if not
    provided.
    """

    target_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    pointing_pattern: typing.Optional[PointingPattern] = None
    reference_coordinate: typing.Optional[TargetReferenceCoordinate] = None
    radial_velocity: typing.Optional[RadialVelocity] = None
    tied_array_beams: typing.Optional[TiedArrayBeams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
