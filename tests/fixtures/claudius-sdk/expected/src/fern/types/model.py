

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_cost import ModelCost


class Model(UniversalBaseModel):
    id: str
    name: str
    description: typing.Optional[str] = None
    family: typing.Optional[str] = None
    reasoning: bool
    cost: ModelCost
    context: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
