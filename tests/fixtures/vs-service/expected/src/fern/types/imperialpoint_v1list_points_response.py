

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .imperialpoint_v1imperial_point import ImperialpointV1ImperialPoint


class ImperialpointV1ListPointsResponse(UniversalBaseModel):
    points: typing.Optional[typing.List[ImperialpointV1ImperialPoint]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
