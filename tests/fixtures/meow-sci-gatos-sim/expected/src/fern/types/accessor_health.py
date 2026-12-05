

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AccessorHealth(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Stable accessor name (e.g. "reader.vessel.orbit").
    """

    since_ut_seconds: float
    error: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
