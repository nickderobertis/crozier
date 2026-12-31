

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .txn_get_response_by_hash_status import TxnGetResponseByHashStatus
from .txn_type import TxnType


class TxnGetResponseByHash(UniversalBaseModel):
    status: typing.Optional[TxnGetResponseByHashStatus] = None
    txn: typing.Optional[TxnType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
