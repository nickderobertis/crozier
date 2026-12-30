

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.transaction import Transaction


class GetItemsIdTransactionsResponse(UniversalBaseModel):
    items: typing.List[Transaction]
    total: int = pydantic.Field()
    """
    Total number of transactions
    """

    page: int = pydantic.Field()
    """
    Current page
    """

    limit: int = pydantic.Field()
    """
    Number of transactions per page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
