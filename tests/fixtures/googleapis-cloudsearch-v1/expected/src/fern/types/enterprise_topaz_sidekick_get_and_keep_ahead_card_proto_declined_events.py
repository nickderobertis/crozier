

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry


class EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents(UniversalBaseModel):
    """
    A list of events where all guests declined.
    """

    events: typing.Optional[typing.List[EnterpriseTopazSidekickAgendaEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents)
