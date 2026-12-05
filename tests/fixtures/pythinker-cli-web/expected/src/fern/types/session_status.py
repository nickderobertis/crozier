

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_status_state import SessionStatusState


class SessionStatus(UniversalBaseModel):
    """
    Runtime status of a web session.
    """

    session_id: str = pydantic.Field()
    """
    Session unique ID
    """

    state: SessionStatusState = pydantic.Field()
    """
    Current session state
    """

    seq: int = pydantic.Field()
    """
    Monotonic sequence number
    """

    worker_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Worker instance ID
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reason for the state transition
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional detail for debugging
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Timestamp for this state
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
