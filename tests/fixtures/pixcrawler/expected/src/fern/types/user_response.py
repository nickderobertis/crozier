

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserResponse(UniversalBaseModel):
    """
    Schema for user response data.

    Includes all user information returned by the API,
    with timestamps for audit trails.

    Attributes:
        id: Unique user identifier
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    email: str = pydantic.Field()
    """
    User email address
    """

    full_name: str = pydantic.Field()
    """
    User full name (letters, spaces, hyphens, dots, apostrophes only)
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether user account is active
    """

    id: str = pydantic.Field()
    """
    User ID (UUID from Supabase auth)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
