

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transaction_payload import TransactionPayload


class UserTransactionRequest(UniversalBaseModel):
    sender: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    sequence_number: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    max_gas_amount: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    gas_unit_price: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    gas_currency_code: str
    expiration_timestamp_secs: str = pydantic.Field()
    """
    Timestamp in seconds, e.g. transaction expiration timestamp.
    """

    payload: TransactionPayload

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
