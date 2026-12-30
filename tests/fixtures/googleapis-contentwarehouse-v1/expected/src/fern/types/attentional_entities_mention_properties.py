

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .attentional_entities_mention_properties_list_entry_info import AttentionalEntitiesMentionPropertiesListEntryInfo
from .attentional_entities_mention_properties_recency import AttentionalEntitiesMentionPropertiesRecency
from .attentional_entities_mention_properties_salience import AttentionalEntitiesMentionPropertiesSalience
from .attentional_entities_mention_properties_source import AttentionalEntitiesMentionPropertiesSource
from .attentional_entities_semantic_role_id import AttentionalEntitiesSemanticRoleId
from .attentional_entities_spatial_properties import AttentionalEntitiesSpatialProperties
from .attentional_entities_surface_form import AttentionalEntitiesSurfaceForm
from .event_id_message import EventIdMessage


class AttentionalEntitiesMentionProperties(UniversalBaseModel):
    """
    Represents the properties of a mention. Next ID: 13
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="The unique device on which the mention occurred. For example, if the user has two Google Home devices, this indicates which of the two was used.",
        ),
    ] = None
    """
    The unique device on which the mention occurred. For example, if the user has two Google Home devices, this indicates which of the two was used.
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[EventIdMessage],
        FieldMetadata(alias="eventId"),
        pydantic.Field(
            alias="eventId",
            description='ID of the event that resulted in this entity mention. For user and system turn AEs, this is taken from the ConversationSnapshotId of the snapshot containing this mention. For client AEs, this is empty. This can be used to join back this particular mention to the specific "turn" in which this mention took place.',
        ),
    ] = None
    """
    ID of the event that resulted in this entity mention. For user and system turn AEs, this is taken from the ConversationSnapshotId of the snapshot containing this mention. For client AEs, this is empty. This can be used to join back this particular mention to the specific "turn" in which this mention took place.
    """

    factoid_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="factoidScore"),
        pydantic.Field(
            alias="factoidScore",
            description="If this mention corresponds to a WebAnswer, then this defines the score associated with that answer.",
        ),
    ] = None
    """
    If this mention corresponds to a WebAnswer, then this defines the score associated with that answer.
    """

    list_entry_info: typing_extensions.Annotated[
        typing.Optional[AttentionalEntitiesMentionPropertiesListEntryInfo],
        FieldMetadata(alias="listEntryInfo"),
        pydantic.Field(
            alias="listEntryInfo", description="If present, this entity was mentioned as part of a larger list."
        ),
    ] = None
    """
    If present, this entity was mentioned as part of a larger list.
    """

    recency: typing.Optional[AttentionalEntitiesMentionPropertiesRecency] = pydantic.Field(default=None)
    """
    Estimates the recency of the mention. This is internally computed at runtime on a turn-by-turn basis.
    """

    role: typing.Optional[AttentionalEntitiesSemanticRoleId] = pydantic.Field(default=None)
    """
    The semantic role that the entity was used in.
    """

    salience: typing.Optional[AttentionalEntitiesMentionPropertiesSalience] = pydantic.Field(default=None)
    """
    How salient this mention is. This field will only be set if the mention is derived from a SearchAnswerValue. See go/webresultsdata-as-aes for more details.
    """

    source: typing.Optional[AttentionalEntitiesMentionPropertiesSource] = pydantic.Field(default=None)
    """
    Contains metadata about the source of the mention.
    """

    spatial_properties: typing_extensions.Annotated[
        typing.Optional[AttentionalEntitiesSpatialProperties],
        FieldMetadata(alias="spatialProperties"),
        pydantic.Field(
            alias="spatialProperties",
            description="If present, properties of visual mentions (e.g., how they are displayed to the user, visibility, etc.).",
        ),
    ] = None
    """
    If present, properties of visual mentions (e.g., how they are displayed to the user, visibility, etc.).
    """

    surface_form: typing_extensions.Annotated[
        typing.Optional[AttentionalEntitiesSurfaceForm],
        FieldMetadata(alias="surfaceForm"),
        pydantic.Field(alias="surfaceForm", description="Details about how this mention was presented."),
    ] = None
    """
    Details about how this mention was presented.
    """

    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unix timestamp noting (approximately) when this mention occurred. We do not guarantee that the time will correspond precisely to when the user uttered/heard a response. If mentions within a single turn have *different* timestamps, they should accurately reflect the order in which the mentions occurred. If that order is unknown, they should all have the same timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
