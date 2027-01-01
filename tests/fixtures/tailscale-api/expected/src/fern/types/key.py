

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_capabilities import KeyCapabilities
from .key_key_type import KeyKeyType


class Key(UniversalBaseModel):
    """
    An API access token or Auth Key.
    """

    id: typing.Optional[str] = None
    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The secret key material (only populated at creation time).
    """

    key_type: typing_extensions.Annotated[
        typing.Optional[KeyKeyType],
        FieldMetadata(alias="keyType"),
        pydantic.Field(
            alias="keyType",
            description='The type of key. Can be one of "auth", "client", "federated", or "api".\n- "auth" refers to machine auth keys.\n- "client" refers to OAuth clients.\n- "federated" refers to federated identities.\n- "api" refers to personal API access tokens or tokens generated using an OAuth client or federated identity.',
        ),
    ] = None
    """
    The type of key. Can be one of "auth", "client", "federated", or "api".
    - "auth" refers to machine auth keys.
    - "client" refers to OAuth clients.
    - "federated" refers to federated identities.
    - "api" refers to personal API access tokens or tokens generated using an OAuth client or federated identity.
    """

    expiry_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expirySeconds"),
        pydantic.Field(
            alias="expirySeconds", description="Duration in seconds until the key expires.\nOnly applies to auth keys."
        ),
    ] = None
    """
    Duration in seconds until the key expires.
    Only applies to auth keys.
    """

    created: typing.Optional[dt.datetime] = None
    updated: typing.Optional[dt.datetime] = None
    expires: typing.Optional[dt.datetime] = None
    revoked: typing.Optional[dt.datetime] = None
    capabilities: typing.Optional[KeyCapabilities] = None
    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of scopes granted to the key.
    
    Only applies to OAuth clients, API access tokens, and federated identities.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of tags associated to the trust credential. 
    Auth keys created with this client must have these exact tags, or tags owned by the client's tags. 
    Mandatory if the scopes include "devices:core" or "auth_keys". 
    
    Only applies to OAuth clients and federated identities.
    """

    description: typing.Optional[str] = None
    invalid: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Response for a revoked (deleted) or expired key will have an `invalid` field set to true.
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userId"),
        pydantic.Field(
            alias="userId",
            description="ID of the user who created this key, empty for keys created by trust credentials.",
        ),
    ] = None
    """
    ID of the user who created this key, empty for keys created by trust credentials.
    """

    audience: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value used when matching against the `aud` claim from an OIDC identity token.
    
    Specifying the audience is optional as Tailscale will generate a secure audience at creation time by default.
    It is recommended to let Tailscale generate the audience unless the identity provider you are integrating with
    requires a specific audience format.
    
    Only applies to federated identities.
    """

    issuer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The issuer of the OIDC identity token used in the token exchange. Must be a valid and publicly reachable https:// URL.
    
    Only applies to federated identities.
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The pattern used when matching against the `sub` claim from an OIDC identity token.
    This pattern can include `*` characters to match against any character.
    
    Only applies to federated identities.
    """

    custom_claim_rules: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="customClaimRules"),
        pydantic.Field(
            alias="customClaimRules",
            description="A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.\nPatterns can include `*` characters to match against any character.\n\nOnly applies to federated identities.",
        ),
    ] = None
    """
    A map of claim names to pattern strings used to match against arbitrary claims in the OIDC identity token.
    Patterns can include `*` characters to match against any character.
    
    Only applies to federated identities.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
