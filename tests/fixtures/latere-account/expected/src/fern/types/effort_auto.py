

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .effort_auto_reads import EffortAutoReads
from .effort_auto_retention import EffortAutoRetention


class EffortAuto(UniversalBaseModel):
    """
    Auto, present while the installation offers it: the routed name that picks Quick or Thorough for each message. A client shows Auto only while this member is present.
    """

    asks: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Present while Auto may ask before a level it does not run by itself: `sustained`, while Auto reads the message and Sustained can run for the caller. A client marks a message `askable` only while this member holds the level.
    """

    available: bool = pydantic.Field()
    """
    Whether a message sent on Auto now would run for the caller: whether one of the levels it picks among is available.
    """

    levels: typing.List[str] = pydantic.Field()
    """
    The ids of the levels Auto picks among, least effort first.
    """

    name: str = pydantic.Field()
    """
    The routed name a session's model is given for Auto.
    """

    reads: EffortAutoReads = pydantic.Field()
    """
    How Auto reads a message: `message`, by what it asks, where the installation chose a decision model that reads it; `shape`, by its length, its files and its links.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when Auto is not available, that is when neither level can run: `budget_exhausted` when a level is closed because the wallet of the caller's context has spent past its credit, else `model_tier_auto_unavailable`, the refusal a message gets then. Quick's free models stay open on a spent wallet, so Auto stays available while they run.
    """

    retention: EffortAutoRetention = pydantic.Field()
    """
    Whether Auto's decision about a message of the caller's may be kept: `provider` while the decision model reading it may keep a request, `none` otherwise, which it is while Auto reads the shape alone or Zero data retention is on for the caller in the token's context.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
