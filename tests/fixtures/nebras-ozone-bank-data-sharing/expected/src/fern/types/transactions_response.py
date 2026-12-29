

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_transaction import CbuaeTransaction
from .paginated_meta import PaginatedMeta


class TransactionsResponse(UniversalBaseModel):
    """
    List of Transactions for an Account.
    """

    data: typing.Optional[typing.List[CbuaeTransaction]] = pydantic.Field(default=None)
    """
    Primary data for the resource.
    """

    meta: typing.Optional[PaginatedMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
