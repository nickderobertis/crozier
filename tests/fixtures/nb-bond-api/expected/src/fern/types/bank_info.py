

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address


class BankInfo(UniversalBaseModel):
    """
    A bank the operator can act as — configured fixture or created from the Banking page. The server holds the signing key; only the address is exposed. Feeds the UI bank selector.
    """

    name: str = pydantic.Field()
    """
    Bank label, e.g. "Nordea Bank"
    """

    address: Address = pydantic.Field()
    """
    The bank's on-chain EVM address as recorded by its TBD contract (getBankAddress) — always chain truth, never derived from server-side key material
    """

    act_as_available: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="actAsAvailable"),
        pydantic.Field(
            alias="actAsAvailable",
            description='Whether the API holds a signing key matching this bank address, i.e. whether "act as bank" mutations (mint / burn / transfer / allowlist) can succeed. False when the environment\'s on-chain bank was not created with a key this API knows',
        ),
    ]
    """
    Whether the API holds a signing key matching this bank address, i.e. whether "act as bank" mutations (mint / burn / transfer / allowlist) can succeed. False when the environment's on-chain bank was not created with a key this API knows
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
