

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IcrsCoordinates(UniversalBaseModel):
    ra_str: typing.Optional[str] = None
    dec_str: typing.Optional[str] = None
    pm_ra: typing.Optional[float] = None
    pm_dec: typing.Optional[float] = None
    parallax: typing.Optional[float] = None
    epoch: typing.Optional[float] = pydantic.Field(default=None)
    """
    Epoch of proper motion, date when proper motion offset was zero. Note this is an astronomical epoch, not a Unix epoch timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
