

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
from .enterprise_topaz_sidekick_common_document import EnterpriseTopazSidekickCommonDocument


class EnterpriseTopazSidekickShareMeetingDocsCardProto(UniversalBaseModel):
    """
    Share meeting docs card proto.
    """

    document: typing.Optional[typing.List[EnterpriseTopazSidekickCommonDocument]] = pydantic.Field(default=None)
    """
    Documents to share for the given meeting.
    """

    event: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = pydantic.Field(default=None)
    """
    Event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickShareMeetingDocsCardProto)
