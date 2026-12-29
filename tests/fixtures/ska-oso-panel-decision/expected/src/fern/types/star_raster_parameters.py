

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StarRasterParameters(UniversalBaseModel):
    """
    StarRasterParameters defines the properties of an observing pattern that
    uses a star raster pattern centred on a reference position.
    """

    row_length_arcsec: typing.Optional[float] = None
    n_rows: typing.Optional[int] = None
    row_offset_angle: typing.Optional[float] = None
    unidirectional: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
