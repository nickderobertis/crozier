

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_many_request_txn_query_networks import GetManyRequestTxnQueryNetworks


class GetManyRequestTxnQuery(UniversalBaseModel):
    networks: typing.Optional[GetManyRequestTxnQueryNetworks] = None
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Count representing the number of transactions required
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
