

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .dispute_lifecycle_stage import DisputeLifecycleStage
from .money import Money
from .offer_history_actor import OfferHistoryActor
from .offer_history_event_type import OfferHistoryEventType
from .offer_type import OfferType


class OfferHistory(UniversalBaseModel):
    """
    The offer history.
    """

    offer_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the event occurred, in [Internet date and time format](http://tools.ietf.org/html/rfc3339#section-5.6).
    """

    actor: typing.Optional[OfferHistoryActor] = pydantic.Field(default=None)
    """
    The event-related actor.
    """

    event_type: typing.Optional[OfferHistoryEventType] = pydantic.Field(default=None)
    """
    The type of the history event.
    """

    offer_type: typing.Optional[OfferType] = None
    offer_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The offer amount.
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user submitted notes.
    """

    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = pydantic.Field(default=None)
    """
    The dispute life cycle stage during the offer event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
