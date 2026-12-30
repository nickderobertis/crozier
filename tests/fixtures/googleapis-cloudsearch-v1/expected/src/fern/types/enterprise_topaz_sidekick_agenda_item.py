

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry
from .enterprise_topaz_sidekick_conflicting_events_card_proto import EnterpriseTopazSidekickConflictingEventsCardProto
from .enterprise_topaz_sidekick_gap import EnterpriseTopazSidekickGap


class EnterpriseTopazSidekickAgendaItem(UniversalBaseModel):
    conflicted_group: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickConflictingEventsCardProto],
        FieldMetadata(alias="conflictedGroup"),
        pydantic.Field(alias="conflictedGroup"),
    ] = None
    gap_before: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickGap], FieldMetadata(alias="gapBefore"), pydantic.Field(alias="gapBefore")
    ] = None
    meeting: typing.Optional[EnterpriseTopazSidekickAgendaEntry] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickAgendaItem)
