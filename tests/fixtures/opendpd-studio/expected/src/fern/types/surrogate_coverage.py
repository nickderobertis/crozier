

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SurrogateCoverage(UniversalBaseModel):
    """
    How far the pre-distorted signal leaves the amplitude range the PA
    surrogate was fitted on. Evidence for an extrapolation warning only: staying
    inside the range does not prove the surrogate valid.
    """

    fitted_peak_abs: float
    fraction_above_fitted_peak: float
    note: str
    u_peak_abs: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
