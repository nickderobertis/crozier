

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ActivityLogResponse(UniversalBaseModel):
    """
    Schema for activity log responses.
    """

    action: str = pydantic.Field()
    """
    Action description
    """

    resource_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of resource affected
    """

    resource_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of resource affected
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional event metadata
    """

    id: int = pydantic.Field()
    """
    Log ID
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User ID (None for system events)
    """

    timestamp: dt.datetime = pydantic.Field()
    """
    Event timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
