

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CrossScanParameters(UniversalBaseModel):
    """
    CrossScanParameters defines the properties of an observing pattern that
    uses a cross scan observing pattern, typically used for pointing
    calibrations.
    """

    offset_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
