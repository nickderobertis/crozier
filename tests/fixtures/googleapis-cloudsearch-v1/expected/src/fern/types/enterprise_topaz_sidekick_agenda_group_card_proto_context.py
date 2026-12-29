

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_group_card_proto_context_events_restrict import (
    EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict,
)


class EnterpriseTopazSidekickAgendaGroupCardProtoContext(UniversalBaseModel):
    """
    The context that resulted in the generation of the card.
    """

    context: typing.Optional[str] = pydantic.Field(default=None)
    """
    User friendly free text that describes the context of the card (e.g. "Next meeting with Bob"). This is largely only applicable when the card is generated from a query.
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    Localized free text that describes the dates represented by the card. Currently, the card will only represent a single day.
    """

    events_restrict: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict],
        FieldMetadata(alias="eventsRestrict"),
        pydantic.Field(
            alias="eventsRestrict",
            description="Represents restrictions applied to the events requested in the user's query.",
        ),
    ] = None
    """
    Represents restrictions applied to the events requested in the user's query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
