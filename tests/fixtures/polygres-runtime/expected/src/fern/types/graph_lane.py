

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .relationship import Relationship


class GraphLane(UniversalBaseModel):
    depth: typing.Optional[int] = None
    rank: typing.Optional[int] = None
    relationships: typing.List[Relationship]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
