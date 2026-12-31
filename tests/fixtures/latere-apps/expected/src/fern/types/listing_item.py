

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_app import AdminApp
from .admin_owner import AdminOwner


class ListingItem(UniversalBaseModel):
    """
    One listing as the review reads it.
    """

    app: AdminApp
    changed: bool
    history: typing.List[typing.Dict[str, typing.Any]]
    listing: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    `state`, `category`, `summary`, `author`, `proposed`, `featured`, `requested_at`, `listed_at`, `decided_at` and the owner's `note`.
    """

    open_reports: int
    owner: AdminOwner
    pictures: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    The `current` release's picture and the `approved` one's.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
