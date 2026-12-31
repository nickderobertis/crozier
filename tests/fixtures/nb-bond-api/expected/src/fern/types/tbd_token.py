

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .big_int_string import BigIntString
from .tbd_bank import TbdBank
from .tbd_holder import TbdHolder
from .tbd_reserve import TbdReserve


class TbdToken(UniversalBaseModel):
    """
    A tokenized bank deposit (TBD) — one ERC-20 per commercial bank, allowlist-gated and WNOK-reserve-backed. The same DTO is returned by the list and the single-token GET.
    """

    address: Address = pydantic.Field()
    """
    TBD contract address — the resource id
    """

    name: str = pydantic.Field()
    """
    Token name, e.g. "TBD Nordea"
    """

    symbol: str = pydantic.Field()
    """
    Token symbol, e.g. "TBDnordea"
    """

    decimals: int = pydantic.Field()
    """
    Always 0 — TBD is denominated in whole units
    """

    total_supply: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="totalSupply"),
        pydantic.Field(alias="totalSupply", description="Total TBD issued, whole units"),
    ]
    """
    Total TBD issued, whole units
    """

    bank: TbdBank
    reserve: typing.Optional[TbdReserve] = None
    holders: typing.List[TbdHolder] = pydantic.Field()
    """
    Allowlisted addresses with their TBD balances (sandbox-scale)
    """

    md5: str = pydantic.Field()
    """
    MD5 of canonical (key-sorted) JSON of this DTO. Server-computed; clients compare as opaque strings for cache validation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
