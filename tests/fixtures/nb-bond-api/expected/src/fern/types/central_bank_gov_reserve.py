

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .big_int_string import BigIntString


class CentralBankGovReserve(UniversalBaseModel):
    address: Address = pydantic.Field()
    """
    BondManager.GOV_RESERVE — the government reserve account (a WNOK holder)
    """

    wnok_balance: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="wnokBalance"),
        pydantic.Field(
            alias="wnokBalance",
            description="Live WNOK balance of the reserve in 1-NOK units. Issuance credits it; buyback, coupon, and redemption debit it.",
        ),
    ]
    """
    Live WNOK balance of the reserve in 1-NOK units. Issuance credits it; buyback, coupon, and redemption debit it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
