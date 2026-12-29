

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .web3signature_nonce import Web3SignatureNonce
from .web3signature_status import Web3SignatureStatus


class Web3Signature(UniversalBaseModel):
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
