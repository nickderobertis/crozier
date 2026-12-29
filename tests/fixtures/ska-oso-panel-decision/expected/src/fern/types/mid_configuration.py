

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frequency_band import FrequencyBand
from .subarray import Subarray


class MidConfiguration(UniversalBaseModel):
    frequency_band: typing.List[FrequencyBand]
    subarrays: typing.List[Subarray]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
