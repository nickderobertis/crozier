

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TriggerEventResponse(UniversalBaseModel):
    """
    Response from triggering an event
    """

    success: bool = pydantic.Field()
    """
    Whether the event was published successfully
    """

    event_id: str = pydantic.Field()
    """
    The unique event ID (ULID) assigned to this event
    """

    event_bridge_event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    EventBridge event ID when synchronous delivery or a completed retry provides it
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
