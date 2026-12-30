

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hex_encoded_bytes import HexEncodedBytes


class AccountSignature_Ed25519Signature(UniversalBaseModel):
    type: typing.Literal["ed25519_signature"] = "ed25519_signature"
    public_key: str
    signature: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AccountSignature_MultiEd25519Signature(UniversalBaseModel):
    type: typing.Literal["multi_ed25519_signature"] = "multi_ed25519_signature"
    public_keys: typing.List[HexEncodedBytes]
    signatures: typing.List[HexEncodedBytes]
    threshold: int
    bitmap: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AccountSignature = typing_extensions.Annotated[
    typing.Union[AccountSignature_Ed25519Signature, AccountSignature_MultiEd25519Signature],
    pydantic.Field(discriminator="type"),
]
