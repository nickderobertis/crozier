

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
from .enterprise_topaz_sidekick_meeting_notes_card_error import EnterpriseTopazSidekickMeetingNotesCardError
from .enterprise_topaz_sidekick_meeting_notes_card_request_can_create_for_item import (
    EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem,
)


class EnterpriseTopazSidekickMeetingNotesCardRequest(UniversalBaseModel):
    """
    Meeting notes card request.
    """

    can_create_for: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem]],
        FieldMetadata(alias="canCreateFor"),
        pydantic.Field(alias="canCreateFor", description="Who are the meeting notes created for."),
    ] = None
    """
    Who are the meeting notes created for.
    """

    error: typing.Optional[EnterpriseTopazSidekickMeetingNotesCardError] = pydantic.Field(default=None)
    """
    The error and reason if known error occured.
    """

    event: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = pydantic.Field(default=None)
    """
    The event to request meeting notes creation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickMeetingNotesCardRequest)
