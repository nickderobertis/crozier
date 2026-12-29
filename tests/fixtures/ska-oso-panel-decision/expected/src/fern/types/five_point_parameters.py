

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FivePointParameters(UniversalBaseModel):
    """
    FivePointParameters defines the properties of an observing pattern that
    uses a five-point observing pattern centred on a reference position.
    """

    offset_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
