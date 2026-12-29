

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GalacticCoordinates(UniversalBaseModel):
    """
    Coordinates defined in a Galactic frame
    """

    l: float = pydantic.Field()
    """
    Galactic longitude in degrees
    """

    b: float = pydantic.Field()
    """
    Galactic latitude in degrees
    """

    pm_l: typing.Optional[float] = pydantic.Field(default=None)
    """
    Proper motion in the longitudinal direction, in mas/yr
    """

    pm_b: typing.Optional[float] = pydantic.Field(default=None)
    """
    Proper motion in the latitudinal direction, in mas/yr
    """

    epoch: typing.Optional[float] = pydantic.Field(default=None)
    """
    Epoch of proper motion, date when proper motion offset was zero. Note this is an astronomical epoch, not a Unix epoch timestamp
    """

    parallax: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
