

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_change import RunChange
from .run_counts import RunCounts
from .run_kind import RunKind
from .run_review import RunReview
from .run_scope import RunScope
from .run_state import RunState


class Run(UniversalBaseModel):
    changes: typing.Optional[typing.List[RunChange]] = pydantic.Field(default=None)
    """
    Each memory the run changed; in a single run's answer only.
    """

    counts: RunCounts = pydantic.Field()
    """
    The memories the run added, updated and removed, applied or waiting, and how many wait for the person.
    """

    created_at: dt.datetime
    decided_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When nothing of the run waited any more.
    """

    ended_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the run ended and its changes were ready.
    """

    expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When what still waits is declined, while something does.
    """

    id: str = pydantic.Field()
    """
    The run's id, the id of the session it ran in.
    """

    kind: RunKind = pydantic.Field()
    """
    What the run changes.
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project whose memory the run changed, when `scope` is `project`.
    """

    review: RunReview = pydantic.Field()
    """
    The review mode the run's changes follow, the person's when it started.
    """

    scope: RunScope
    state: RunState
    trigger_id: str = pydantic.Field()
    """
    The Always on item the run is one of.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
