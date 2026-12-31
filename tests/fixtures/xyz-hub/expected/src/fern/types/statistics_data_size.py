

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .estimated import Estimated


class StatisticsDataSize(UniversalBaseModel):
    """
    The amount of bytes that are allocated in the storage for this space.
    """

    value: typing.Optional[int] = None
    estimated: typing.Optional[Estimated] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
