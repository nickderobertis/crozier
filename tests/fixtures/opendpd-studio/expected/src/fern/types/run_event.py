

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_event_type import RunEventType


class RunEvent(UniversalBaseModel):
    """
    Append-only, strictly increasing ``seq`` per run. Clients resume from
    the last ``seq`` they saw; when the server can no longer replay from that
    point it answers with a snapshot requirement instead of guessing.
    """

    payload: typing.Optional[typing.Dict[str, typing.Any]] = None
    run_id: str
    seq: int
    ts: dt.datetime
    type: RunEventType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
