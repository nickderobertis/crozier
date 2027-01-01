

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .central_bank_gov_reserve import CentralBankGovReserve
from .central_bank_wnok import CentralBankWnok


class CentralBank(UniversalBaseModel):
    """
    Central Bank operator summary
    """

    address: Address = pydantic.Field()
    """
    The CB operator's EVM address
    """

    available: bool = pydantic.Field()
    """
    False when CENTRAL_BANK_PK is unset or the WNOK contract is not registered — endpoints respond 503
    """

    wnok: typing.Optional[CentralBankWnok] = pydantic.Field(default=None)
    """
    WNOK binding state. Null when WNOK is unreachable.
    """

    gov_reserve: typing_extensions.Annotated[
        typing.Optional[CentralBankGovReserve],
        FieldMetadata(alias="govReserve"),
        pydantic.Field(
            alias="govReserve",
            description="The government reserve account every bond cash leg settles against, with its WNOK balance. Null when BondManager is unavailable.",
        ),
    ] = None
    """
    The government reserve account every bond cash leg settles against, with its WNOK balance. Null when BondManager is unavailable.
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
