

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_key_scope import ApiKeyScope


class ApiKeySecret(UniversalBaseModel):
    """
    Returned only by `POST /api-keys` and `POST /api-keys/{id}/rotate`. `key` is the full secret
    and is shown exactly once — it is stored only as an HMAC-SHA256 hash and cannot be retrieved
    again.
    """

    id: str
    key: str = pydantic.Field()
    """
    The full secret — `vw_` followed by 64 hex characters. Shown once, never again.
    """

    key_prefix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="keyPrefix"),
        pydantic.Field(alias="keyPrefix", description="First 8 characters of `key`."),
    ]
    """
    First 8 characters of `key`.
    """

    key_suffix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="keySuffix"),
        pydantic.Field(alias="keySuffix", description="Last 8 characters of `key`."),
    ]
    """
    Last 8 characters of `key`.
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
        typing.Optional[dt.datetime],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(
            alias="expiresAt", description="Always set. Defaults to 365 days from creation when not supplied."
        ),
    ] = None
    """
    Always set. Defaults to 365 days from creation when not supplied.
    """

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
        typing.Optional[dt.datetime], FieldMetadata(alias="lastUsed"), pydantic.Field(alias="lastUsed")
    ] = None
    rotated_from_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rotatedFromId"),
        pydantic.Field(
            alias="rotatedFromId",
            description="Only present on a rotate response — the id of the key this one replaced.",
        ),
    ] = None
    """
    Only present on a rotate response — the id of the key this one replaced.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
