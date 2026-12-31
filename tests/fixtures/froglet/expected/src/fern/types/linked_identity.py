

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LinkedIdentity(UniversalBaseModel):
    """
    Cross-identity link (e.g. a Nostr public key attesting this provider).
    """

    identity_kind: str
    identity: str = pydantic.Field()
    """
    The external identity (e.g. Nostr hex pubkey).
    """

    scope: typing.List[str] = pydantic.Field()
    """
    Scopes granted to this linked identity.
    """

    created_at: int
    expires_at: typing.Optional[int] = None
    signature_algorithm: str
    linked_signature: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
