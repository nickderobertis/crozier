

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ActivityStatisticsResponseDto(UniversalBaseModel):
    comments: int = pydantic.Field()
    """
    Number of comments
    """

    likes: int = pydantic.Field()
    """
    Number of likes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
