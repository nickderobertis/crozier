

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiActionV2SupportedFeatures(UniversalBaseModel):
    """
    The features supported by the ActionV2 protocol. Note that after we move on to ConversationProto for all surfaces we can remove this message.
    """

    express_url_in_settings_response_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="expressUrlInSettingsResponseSupported"),
        pydantic.Field(
            alias="expressUrlInSettingsResponseSupported",
            description="This flag is used to work around a bug in AGSA 6.8 that got away. The bug prevents users from accessing their shopping list if the URL of the shopping list is not a keep.google.com URL. This will happen when switch the backend that stores the shopping list from Keep to a backend maintained by the Google Shopping Express team.",
        ),
    ] = None
    """
    This flag is used to work around a bug in AGSA 6.8 that got away. The bug prevents users from accessing their shopping list if the URL of the shopping list is not a keep.google.com URL. This will happen when switch the backend that stores the shopping list from Keep to a backend maintained by the Google Shopping Express team.
    """

    reconnect_client_input_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="reconnectClientInputSupported"),
        pydantic.Field(
            alias="reconnectClientInputSupported",
            description="Whether client supports reconnect client input in action v2 payload. This capability is needed to determine if client supports parsing client input payload from actionv2 proto for workflow purposes. See go/personal-workflow. OWNER:nyzstar,vvvemuri.",
        ),
    ] = None
    """
    Whether client supports reconnect client input in action v2 payload. This capability is needed to determine if client supports parsing client input payload from actionv2 proto for workflow purposes. See go/personal-workflow. OWNER:nyzstar,vvvemuri.
    """

    simple_action_v2punt_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="simpleActionV2PuntSupported"),
        pydantic.Field(
            alias="simpleActionV2PuntSupported",
            description="Whether or not the surface supports a simple UnsupportedAction instead of a ModalState punt card for rendering. For ActionV2 punt cards, the ModalState extension on the ResourceSet is the canonical way of building punt cards. However, while most all devices support the ActionV2 protocol, not all devices handle the ModalState rendering as part of the ActionV2. For these devices, we want to build a modified ActionV2 for punt cards which omits this ModalState. At present, this is only Android Wear and should not be used for other devices if they support ModalState or Conversation protocol.",
        ),
    ] = None
    """
    Whether or not the surface supports a simple UnsupportedAction instead of a ModalState punt card for rendering. For ActionV2 punt cards, the ModalState extension on the ResourceSet is the canonical way of building punt cards. However, while most all devices support the ActionV2 protocol, not all devices handle the ModalState rendering as part of the ActionV2. For these devices, we want to build a modified ActionV2 for punt cards which omits this ModalState. At present, this is only Android Wear and should not be used for other devices if they support ModalState or Conversation protocol.
    """

    supported_action_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportedActionType"),
        pydantic.Field(
            alias="supportedActionType",
            description='A list of all the action types supported by the client. These should be the string representation of majel.ActionTypes within "quality/majel/api/proto/action_v2.proto".',
        ),
    ] = None
    """
    A list of all the action types supported by the client. These should be the string representation of majel.ActionTypes within "quality/majel/api/proto/action_v2.proto".
    """

    take_screenshot_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="takeScreenshotSupported"),
        pydantic.Field(
            alias="takeScreenshotSupported",
            description="Checks if screenshots can be taken on the client. This field is set on the client from AGSA 7.2 onwards.",
        ),
    ] = None
    """
    Checks if screenshots can be taken on the client. This field is set on the client from AGSA 7.2 onwards.
    """

    voice_delight_immersive_ui_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="voiceDelightImmersiveUiSupported"),
        pydantic.Field(
            alias="voiceDelightImmersiveUiSupported",
            description="If IMMERSIVE_ACTIONS UiType is supported by the client.",
        ),
    ] = None
    """
    If IMMERSIVE_ACTIONS UiType is supported by the client.
    """

    voice_delight_stickers_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="voiceDelightStickersSupported"),
        pydantic.Field(
            alias="voiceDelightStickersSupported",
            description="If Voice Delight Stickers are supported by the client. In order to support Voice Delight stickers, the client should know how to extract sticker_url from VoiceDelightSystemInteractionSegment.",
        ),
    ] = None
    """
    If Voice Delight Stickers are supported by the client. In order to support Voice Delight stickers, the client should know how to extract sticker_url from VoiceDelightSystemInteractionSegment.
    """

    voice_delight_suggestions_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="voiceDelightSuggestionsSupported"),
        pydantic.Field(
            alias="voiceDelightSuggestionsSupported",
            description="If Voice Delight Suggestion Chips are supported by the client. In order to support Voice Delight Suggestion Chips, the client should know how to extract suggestions form VoiceDelightSystemInteraction.ResourceSet.",
        ),
    ] = None
    """
    If Voice Delight Suggestion Chips are supported by the client. In order to support Voice Delight Suggestion Chips, the client should know how to extract suggestions form VoiceDelightSystemInteraction.ResourceSet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
