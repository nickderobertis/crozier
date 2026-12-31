

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IdentityInfo(UniversalBaseModel):
    """
    Node identity (returned by `/v1/node/identity` and embedded in capabilities).
    """

    node_id: str = pydantic.Field()
    """
    Stable node identifier (hex 32-byte x-only secp256k1 public key).
    """

    public_key: str = pydantic.Field()
    """
    Same as `node_id`; the hex-encoded x-only secp256k1 public key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
