

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .big_int_string import BigIntString


class CentralBankWnok(UniversalBaseModel):
    contract_address: typing_extensions.Annotated[
        Address, FieldMetadata(alias="contractAddress"), pydantic.Field(alias="contractAddress")
    ]
    balance: BigIntString = pydantic.Field()
    """
    CB account balance in 1-NOK units
    """

    total_supply: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="totalSupply"),
        pydantic.Field(
            alias="totalSupply", description="Total WNOK in existence (minted minus burned), in 1-NOK units"
        ),
    ]
    """
    Total WNOK in existence (minted minus burned), in 1-NOK units
    """

    allowlist_size: typing_extensions.Annotated[
        int, FieldMetadata(alias="allowlistSize"), pydantic.Field(alias="allowlistSize")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
