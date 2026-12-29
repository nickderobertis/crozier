

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.item import Item


class GetPortfoliosIdItemsResponse(UniversalBaseModel):
    items: typing.List[Item]
    total: int = pydantic.Field()
    """
    Total number of items
    """

    page: int = pydantic.Field()
    """
    Current page
    """

    limit: int = pydantic.Field()
    """
    Number of items per page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
