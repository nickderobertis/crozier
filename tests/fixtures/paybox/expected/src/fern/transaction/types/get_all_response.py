

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.txn_array import TxnArray
from .get_all_response_status import GetAllResponseStatus


class GetAllResponse(UniversalBaseModel):
    status: typing.Optional[GetAllResponseStatus] = None
    txns: typing.Optional[TxnArray] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
