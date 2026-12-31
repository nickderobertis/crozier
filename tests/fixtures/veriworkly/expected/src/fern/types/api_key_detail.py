

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_key_scope import ApiKeyScope


class ApiKeyDetail(UniversalBaseModel):
    """
    The full metadata record for a single key, returned by `GET /api-keys/{id}`. Identical to
    `ApiKeySecret` minus `key` — the secret itself is unrecoverable after creation.
    """

    id: str
    key_prefix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="keyPrefix"),
        pydantic.Field(alias="keyPrefix", description="First 8 characters of the key."),
    ]
    """
    First 8 characters of the key.
    """

    key_suffix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="keySuffix"),
        pydantic.Field(
            alias="keySuffix", description="Last 8 characters of the key. Not enough to reconstruct the secret."
        ),
    ]
    """
    Last 8 characters of the key. Not enough to reconstruct the secret.
    """

    name: str
    user_id: typing_extensions.Annotated[str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId")]
    is_active: typing_extensions.Annotated[bool, FieldMetadata(alias="isActive"), pydantic.Field(alias="isActive")]
    rate_limit: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="rateLimit"),
        pydantic.Field(alias="rateLimit", description="Requests allowed per 15-minute window for this key."),
    ]
    """
    Requests allowed per 15-minute window for this key.
    """

    scopes: typing.List[ApiKeyScope]
    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    revoked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="revokedAt"), pydantic.Field(alias="revokedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    last_used: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastUsed"),
        pydantic.Field(
            alias="lastUsed",
            description="Written at most once every 5 minutes per key, so it lags real usage slightly.",
        ),
    ] = None
    """
    Written at most once every 5 minutes per key, so it lags real usage slightly.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
