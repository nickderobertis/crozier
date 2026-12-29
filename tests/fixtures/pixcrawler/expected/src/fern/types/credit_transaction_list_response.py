

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .credit_transaction_response import CreditTransactionResponse


class CreditTransactionListResponse(UniversalBaseModel):
    """
    Schema for credit transaction list response.
    """

    data: typing.List[CreditTransactionResponse] = pydantic.Field()
    """
    List of credit transactions
    """

    meta: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Pagination metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
