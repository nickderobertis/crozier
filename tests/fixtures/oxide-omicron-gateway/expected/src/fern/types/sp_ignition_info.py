

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sp_identifier import SpIdentifier
from .sp_ignition import SpIgnition


class SpIgnitionInfo(UniversalBaseModel):
    details: SpIgnition
    id: SpIdentifier

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
