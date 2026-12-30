

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
from .enterprise_topaz_sidekick_meeting_notes_card_error_reason import (
    EnterpriseTopazSidekickMeetingNotesCardErrorReason,
)


class EnterpriseTopazSidekickMeetingNotesCardError(UniversalBaseModel):
    """
    Errors in the creation of meeting notes.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the reason why create-meeting-notes failed.
    """

    event: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = pydantic.Field(default=None)
    """
    The event to request meeting notes creation
    """

    reason: typing.Optional[EnterpriseTopazSidekickMeetingNotesCardErrorReason] = pydantic.Field(default=None)
    """
    The reason why create-meeting-notes failed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickMeetingNotesCardError)
