

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry


class EnterpriseTopazSidekickMeetingNotesCardProto(UniversalBaseModel):
    """
    Information about the meeting notes created.
    """

    event: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = pydantic.Field(default=None)
    """
    The event to request meeting notes creation.
    """

    file_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileId"),
        pydantic.Field(alias="fileId", description="Google Drive ID (a.k.a. resource ID) of the file."),
    ] = None
    """
    Google Drive ID (a.k.a. resource ID) of the file.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title we want to show for meeting notes in the answer card
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    New URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickMeetingNotesCardProto)
