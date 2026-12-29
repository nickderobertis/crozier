

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry import EnterpriseTopazSidekickAgendaEntry


class EnterpriseTopazSidekickConflictingEventsCardProto(UniversalBaseModel):
    """
    Conflicting meetings card proto.
    """

    conflicting_event: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickAgendaEntry]],
        FieldMetadata(alias="conflictingEvent"),
        pydantic.Field(alias="conflictingEvent", description="All the events that conflict with main_event."),
    ] = None
    """
    All the events that conflict with main_event.
    """

    main_event: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAgendaEntry],
        FieldMetadata(alias="mainEvent"),
        pydantic.Field(alias="mainEvent", description="The event identified as being the most important."),
    ] = None
    """
    The event identified as being the most important.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickConflictingEventsCardProto)
