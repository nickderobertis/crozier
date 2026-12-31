

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .estimated import Estimated


class StatisticsMinVersion(UniversalBaseModel):
    """
    The version number of the oldest available version of the features within the space.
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
