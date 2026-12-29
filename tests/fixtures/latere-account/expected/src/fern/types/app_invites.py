

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_access_person import AppAccessPerson
from .app_invites_skipped_item import AppInvitesSkippedItem


class AppInvites(UniversalBaseModel):
    people: typing.List[AppAccessPerson]
    skipped: typing.List[AppInvitesSkippedItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
