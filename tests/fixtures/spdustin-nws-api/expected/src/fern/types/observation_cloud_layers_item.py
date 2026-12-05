

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metar_sky_coverage import MetarSkyCoverage
from .quantitative_value import QuantitativeValue


class ObservationCloudLayersItem(UniversalBaseModel):
    base: QuantitativeValue
    amount: MetarSkyCoverage

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
