

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_group_card_proto_context import (
    EnterpriseTopazSidekickAgendaGroupCardProtoContext,
)
from .enterprise_topaz_sidekick_agenda_item import EnterpriseTopazSidekickAgendaItem


class EnterpriseTopazSidekickAgendaGroupCardProto(UniversalBaseModel):
    agenda_item: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickAgendaItem]],
        FieldMetadata(alias="agendaItem"),
        pydantic.Field(alias="agendaItem"),
    ] = None
    context: typing.Optional[EnterpriseTopazSidekickAgendaGroupCardProtoContext] = None
    current_agenda_item: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAgendaItem],
        FieldMetadata(alias="currentAgendaItem"),
        pydantic.Field(alias="currentAgendaItem"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickAgendaGroupCardProto)
