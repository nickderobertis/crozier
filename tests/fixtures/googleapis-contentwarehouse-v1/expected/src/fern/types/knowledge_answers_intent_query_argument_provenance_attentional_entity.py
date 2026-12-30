

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attentional_entities_mention_properties import AttentionalEntitiesMentionProperties


class KnowledgeAnswersIntentQueryArgumentProvenanceAttentionalEntity(UniversalBaseModel):
    """
    The value is carried over from an attentional entity. For example, in a dialog about a movie that publishes an attentional entity for /m/matrix: U: What is the cast. [Cast(location=/m/matrix)] G: The cast includes Keanu Reeves and others. U: Great, buy some tickets. [BuyTickets(movie=/m/matrix)] On the second user query, the "movie" argument would have a provenance of ATTENTIONAL_ENTITY.
    """

    attentional_entity_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attentionalEntityKey"),
        pydantic.Field(
            alias="attentionalEntityKey",
            description="This key can be used to recover the attentional entity from the corresponding attentional_entities::EntityCache.",
        ),
    ] = None
    """
    This key can be used to recover the attentional entity from the corresponding attentional_entities::EntityCache.
    """

    mention_properties: typing_extensions.Annotated[
        typing.Optional[AttentionalEntitiesMentionProperties],
        FieldMetadata(alias="mentionProperties"),
        pydantic.Field(alias="mentionProperties", description="Source information from the AttentionalEntityReader."),
    ] = None
    """
    Source information from the AttentionalEntityReader.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
