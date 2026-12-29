

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SinglePointParameters(UniversalBaseModel):
    """
    SinglePointParameters defines the properties for an observing pattern
    consisting of a single receptor pointing with an optional offset from
    the reference position.
    """

    offset_x_arcsec: typing.Optional[float] = None
    offset_y_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
