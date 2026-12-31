

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hex_encoded_bytes import HexEncodedBytes


class MultiEd25519Signature(UniversalBaseModel):
    """
    Multi ed25519 signature, please refer to https://github.com/aptos-labs/aptos-core/tree/main/specifications/crypto#multi-signatures for more details.
    """

    public_keys: typing.List[HexEncodedBytes] = pydantic.Field()
    """
    all public keys of the sender account
    """

    signatures: typing.List[HexEncodedBytes] = pydantic.Field()
    """
    signatures created based on the `threshold`
    """

    threshold: int = pydantic.Field()
    """
    The threshold of the multi ed25519 account key.
    """

    bitmap: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
