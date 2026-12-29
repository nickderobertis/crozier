

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrderBookItems(UniversalBaseModel):
    asks: typing.Optional[typing.List[typing.List[float]]] = pydantic.Field(default=None)
    """
    The outer list is sorted ascending by ask price.
    """

    bids: typing.Optional[typing.List[typing.List[float]]] = pydantic.Field(default=None)
    """
    The outer list is sorted descending by bid price.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
