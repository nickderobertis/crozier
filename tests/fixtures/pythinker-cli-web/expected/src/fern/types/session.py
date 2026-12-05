

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_status import SessionStatus


class Session(UniversalBaseModel):
    """
    Web UI session metadata.
    """

    session_id: str = pydantic.Field()
    """
    Session unique ID
    """

    title: str = pydantic.Field()
    """
    Session title derived from pythinker-code history
    """

    last_updated: dt.datetime = pydantic.Field()
    """
    Last updated timestamp
    """

    is_running: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the session is running
    """

    status: typing.Optional[SessionStatus] = pydantic.Field(default=None)
    """
    Session runtime status
    """

    work_dir: typing.Optional[str] = pydantic.Field(default=None)
    """
    Working directory for the session
    """

    session_dir: typing.Optional[str] = pydantic.Field(default=None)
    """
    Session directory path
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the session is archived
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
