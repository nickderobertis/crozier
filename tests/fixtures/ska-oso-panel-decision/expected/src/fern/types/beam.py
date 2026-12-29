

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .beam_beam_coordinate import BeamBeamCoordinate


class Beam(UniversalBaseModel):
    """
    Tied Array Beam arguments.

    Args:
        beam_id (int): integer identifying this tied-array beam. It should be unique within each tied-array-beam class
        beam_name (str): string
        beam_coordinate (EquatorialCoordinatesPST): position on sky at which beam will be formed. It should lie within the HPBW of the station beam
        stn_weights (List(float)): array of weights, one for each station.
    """

    beam_id: int
    beam_name: typing.Optional[str] = None
    beam_coordinate: BeamBeamCoordinate
    stn_weights: typing.Optional[typing.List[float]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
