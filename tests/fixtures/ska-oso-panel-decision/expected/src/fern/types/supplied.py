

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity
from .results_type import ResultsType


class Supplied(UniversalBaseModel):
    supplied_type: ResultsType = pydantic.Field()
    """
    Indicates which option the quantity relates to
    """

    quantity: Quantity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
