

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .big_int_string import BigIntString


class TbdReserve(UniversalBaseModel):
    wnok_balance: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="wnokBalance"),
        pydantic.Field(alias="wnokBalance", description="Owning bank's WNOK balance — the central-bank-money reserve"),
    ]
    """
    Owning bank's WNOK balance — the central-bank-money reserve
    """

    backed: bool = pydantic.Field()
    """
    True when the bank WNOK reserve covers the TBD supply (reserve >= totalSupply). Informational only — 1:1 backing is not enforced on-chain.
    """

    bank_allowlisted: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="bankAllowlisted"),
        pydantic.Field(
            alias="bankAllowlisted",
            description="True when the owning bank's address is on the WNOK allowlist — i.e. it can hold the WNOK reserve and settle cross-bank in WNOK.",
        ),
    ]
    """
    True when the owning bank's address is on the WNOK allowlist — i.e. it can hold the WNOK reserve and settle cross-bank in WNOK.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
