

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_key_permission import ApiKeyPermission
from .api_key_status import ApiKeyStatus


class ApiKeyCreateResponse(UniversalBaseModel):
    """
    Schema for API key creation response (includes full key once).
    """

    name: str = pydantic.Field()
    """
    User-friendly key name
    """

    permissions: typing.Optional[typing.List[ApiKeyPermission]] = pydantic.Field(default=None)
    """
    List of permissions
    """

    rate_limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Requests per hour limit
    """

    expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Optional expiration timestamp
    """

    id: str = pydantic.Field()
    """
    Key ID
    """

    user_id: str = pydantic.Field()
    """
    User ID
    """

    key_prefix: str = pydantic.Field()
    """
    Key prefix for identification
    """

    status: ApiKeyStatus = pydantic.Field()
    """
    Key status
    """

    usage_count: int = pydantic.Field()
    """
    Total number of uses
    """

    last_used_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last usage timestamp
    """

    last_used_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last IP address
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    key: str = pydantic.Field()
    """
    Full API key (only shown once)
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if key is active and not expired.
    """

    is_expired: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if key is expired.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
