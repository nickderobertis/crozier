

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card import Card
from .listing_actions_item import ListingActionsItem
from .listing_state import ListingState


class Listing(UniversalBaseModel):
    """
    An app's place in the gallery as its owner reads it.
    """

    actions: typing.List[ListingActionsItem]
    app: str = pydantic.Field()
    """
    The app's slug.
    """

    author: typing.Optional[str] = None
    blocked: typing.Optional[str] = pydantic.Field(default=None)
    """
    Why the caller cannot ask now: `listing_needs_public`, `listing_app_unavailable`, `gallery_off_for_organization`, `role_insufficient`, or another reason of the authorizer.
    """

    category: typing.Optional[str] = None
    decision: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The last decision: `outcome` (approved, declined, removed, change_declined), `at`, `reason`, the rule's `clause`, the reviewer's `explanation`, the `ground`, `automated` (always false) and `after_report`.
    """

    gallery_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The app's page in the gallery while it is listed.
    """

    listed_at: typing.Optional[dt.datetime] = None
    proposed: typing.Optional[Card] = pydantic.Field(default=None)
    """
    A change of a listed card that waits for review.
    """

    requested_at: typing.Optional[dt.datetime] = None
    state: ListingState
    summary: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
