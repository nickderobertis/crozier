

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_status import AdminStatus
from .web3signature_nonce import Web3SignatureNonce
from .web3signature_status import Web3SignatureStatus


class Web3WalletVerification_Web3MetamaskSignature(UniversalBaseModel):
    strategy: typing.Literal["web3_metamask_signature"] = "web3_metamask_signature"
    status: Web3SignatureStatus
    nonce: Web3SignatureNonce
    attempts: typing.Optional[int] = None
    expire_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Web3WalletVerification_Admin(UniversalBaseModel):
    strategy: typing.Literal["admin"] = "admin"
    status: AdminStatus
    attempts: typing.Optional[int] = None
    expire_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Web3WalletVerification = typing_extensions.Annotated[
    typing.Union[Web3WalletVerification_Web3MetamaskSignature, Web3WalletVerification_Admin],
    pydantic.Field(discriminator="strategy"),
]
