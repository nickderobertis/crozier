

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .passkey_nonce import PasskeyNonce
from .passkey_status import PasskeyStatus
from .passkey_strategy import PasskeyStrategy


class Passkey(UniversalBaseModel):
    status: PasskeyStatus
    strategy: PasskeyStrategy
    nonce: typing.Optional[PasskeyNonce] = None
    attempts: typing.Optional[int] = None
    expire_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
