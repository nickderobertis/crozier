

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_abuse_type import AbuseiamAbuseType
from .abuseiam_content_restriction import AbuseiamContentRestriction
from .apps_people_activity_backend_destination_stream import AppsPeopleActivityBackendDestinationStream
from .social_stanza_delivery_restriction import SocialStanzaDeliveryRestriction
from .social_stanza_moderation_info import SocialStanzaModerationInfo
from .social_stanza_stanza_restriction_appeal_state import SocialStanzaStanzaRestrictionAppealState
from .social_stanza_stanza_restriction_delete_reason_item import SocialStanzaStanzaRestrictionDeleteReasonItem
from .social_stanza_stanza_restriction_moderation_state import SocialStanzaStanzaRestrictionModerationState


class SocialStanzaStanzaRestriction(UniversalBaseModel):
    """
    Contains various restriction information about a stanza, derived from properties of the stanza, the viewer and the creator. Restrictions stored in this message are not related to direct/indirect relationship between the viewer and the creator of stanza. Some examples are: - Abusive - Legal - Racy - Content not suitable for age - Porn - Blocked by country/geo of viewer. - Restricted by stanza creator (not the user specific block). - etc... Please see go/stanza-abuse-flow for more details.
    """

    abuse_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamAbuseType]],
        FieldMetadata(alias="abuseTypes"),
        pydantic.Field(alias="abuseTypes", description="The abuses."),
    ] = None
    """
    The abuses.
    """

    appeal_state: typing_extensions.Annotated[
        typing.Optional[SocialStanzaStanzaRestrictionAppealState],
        FieldMetadata(alias="appealState"),
        pydantic.Field(alias="appealState", description="The appeal state."),
    ] = None
    """
    The appeal state.
    """

    content_restriction: typing_extensions.Annotated[
        typing.Optional[AbuseiamContentRestriction],
        FieldMetadata(alias="contentRestriction"),
        pydantic.Field(
            alias="contentRestriction",
            description="Field to explain various restrictions of the Stanza. Some examples of restrictions are: - Not permitted because of legal restrictions of geography/country of viewer or creator. - Content not suitable for current viewer i.e. porn, abusive, racy. - Creator restricted the content to an age group. - etc...",
        ),
    ] = None
    """
    Field to explain various restrictions of the Stanza. Some examples of restrictions are: - Not permitted because of legal restrictions of geography/country of viewer or creator. - Content not suitable for current viewer i.e. porn, abusive, racy. - Creator restricted the content to an age group. - etc...
    """

    delete_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialStanzaStanzaRestrictionDeleteReasonItem]],
        FieldMetadata(alias="deleteReason"),
        pydantic.Field(
            alias="deleteReason",
            description="Delete reasons. This is a repeated field because an stanza can be deleted multiple times due to different reasons such as user_delete, admin_delete.",
        ),
    ] = None
    """
    Delete reasons. This is a repeated field because an stanza can be deleted multiple times due to different reasons such as user_delete, admin_delete.
    """

    delivery_restriction: typing_extensions.Annotated[
        typing.Optional[SocialStanzaDeliveryRestriction],
        FieldMetadata(alias="deliveryRestriction"),
        pydantic.Field(alias="deliveryRestriction", description="Delivery restrictions, if present."),
    ] = None
    """
    Delivery restrictions, if present.
    """

    destination_stream: typing_extensions.Annotated[
        typing.Optional[AppsPeopleActivityBackendDestinationStream],
        FieldMetadata(alias="destinationStream"),
        pydantic.Field(alias="destinationStream"),
    ] = None
    moderation_info: typing_extensions.Annotated[
        typing.Optional[SocialStanzaModerationInfo],
        FieldMetadata(alias="moderationInfo"),
        pydantic.Field(
            alias="moderationInfo",
            description="The moderation info. At write time, this field is only allowed to be set when moderator_type is AUTO_MODERATOR. For other moderator types, moderation_reason is the only field that can be set by clients.",
        ),
    ] = None
    """
    The moderation info. At write time, this field is only allowed to be set when moderator_type is AUTO_MODERATOR. For other moderator types, moderation_reason is the only field that can be set by clients.
    """

    moderation_state: typing_extensions.Annotated[
        typing.Optional[SocialStanzaStanzaRestrictionModerationState],
        FieldMetadata(alias="moderationState"),
        pydantic.Field(alias="moderationState", description="The moderation state."),
    ] = None
    """
    The moderation state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SocialStanzaStanzaRestriction)
