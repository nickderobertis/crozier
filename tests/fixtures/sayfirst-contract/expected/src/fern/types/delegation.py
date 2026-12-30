

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .delegation_chain_item import DelegationChainItem


class Delegation(UniversalBaseModel):
    """
    Declared by the peer, not verified by the daemon. Every length bound is counted in UTF-8 bytes and published as x-max-bytes; maxLength is the weaker code-point bound a generic validator can check on its own.
    """

    chain: typing.List[DelegationChainItem]
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
