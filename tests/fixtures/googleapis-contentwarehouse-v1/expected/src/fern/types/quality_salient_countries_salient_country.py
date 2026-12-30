

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QualitySalientCountriesSalientCountry(UniversalBaseModel):
    """
    This is a measure of how salient this country is for the document.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    2-letter country format.
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    How salient this country is for the document. [0,1] range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
