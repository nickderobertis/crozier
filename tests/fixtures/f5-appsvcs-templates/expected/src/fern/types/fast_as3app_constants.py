

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fast_as3app_constants_fast import FastAs3AppConstantsFast


class FastAs3AppConstants(UniversalBaseModel):
    fast: typing.Optional[FastAs3AppConstantsFast] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
