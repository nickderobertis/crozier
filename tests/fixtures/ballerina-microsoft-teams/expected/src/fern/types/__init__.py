



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_result_part import ActionResultPart
    from .action_result_part_collection_response import ActionResultPartCollectionResponse
    from .action_result_part_error import ActionResultPartError
    from .add_members_request import AddMembersRequest
    from .album import Album
    from .audio import Audio
    from .base_collection_pagination_count_response import BaseCollectionPaginationCountResponse
    from .base_delta_function_response import BaseDeltaFunctionResponse
    from .base_item import BaseItem
    from .base_item_created_by import BaseItemCreatedBy
    from .base_item_last_modified_by import BaseItemLastModifiedBy
    from .base_item_parent_reference import BaseItemParentReference
    from .body_type import BodyType
    from .bundle import Bundle
    from .bundle_album import BundleAlbum
    from .channel import Channel
    from .channel_collection_response import ChannelCollectionResponse
    from .channel_identity import ChannelIdentity
    from .channel_layout_type import ChannelLayoutType
    from .channel_membership_type import ChannelMembershipType
    from .channel_migration_mode import ChannelMigrationMode
    from .channel_summary import ChannelSummary
    from .chat_message import ChatMessage
    from .chat_message_actions import ChatMessageActions
    from .chat_message_attachment import ChatMessageAttachment
    from .chat_message_channel_identity import ChatMessageChannelIdentity
    from .chat_message_collection_response import ChatMessageCollectionResponse
    from .chat_message_delta_collection_response import ChatMessageDeltaCollectionResponse
    from .chat_message_event_detail import ChatMessageEventDetail
    from .chat_message_from import ChatMessageFrom
    from .chat_message_from_identity_set import ChatMessageFromIdentitySet
    from .chat_message_history_item import ChatMessageHistoryItem
    from .chat_message_history_item_reaction import ChatMessageHistoryItemReaction
    from .chat_message_hosted_content import ChatMessageHostedContent
    from .chat_message_hosted_content_collection_response import ChatMessageHostedContentCollectionResponse
    from .chat_message_importance import ChatMessageImportance
    from .chat_message_mention import ChatMessageMention
    from .chat_message_mention_mentioned import ChatMessageMentionMentioned
    from .chat_message_mentioned_identity_set import ChatMessageMentionedIdentitySet
    from .chat_message_mentioned_identity_set_conversation import ChatMessageMentionedIdentitySetConversation
    from .chat_message_policy_violation import ChatMessagePolicyViolation
    from .chat_message_policy_violation_dlp_action import ChatMessagePolicyViolationDlpAction
    from .chat_message_policy_violation_dlp_action_types import ChatMessagePolicyViolationDlpActionTypes
    from .chat_message_policy_violation_policy_tip import ChatMessagePolicyViolationPolicyTip
    from .chat_message_policy_violation_user_action import ChatMessagePolicyViolationUserAction
    from .chat_message_policy_violation_user_action_types import ChatMessagePolicyViolationUserActionTypes
    from .chat_message_policy_violation_verdict_details import ChatMessagePolicyViolationVerdictDetails
    from .chat_message_policy_violation_verdict_details_types import ChatMessagePolicyViolationVerdictDetailsTypes
    from .chat_message_reaction import ChatMessageReaction
    from .chat_message_reaction_identity_set import ChatMessageReactionIdentitySet
    from .chat_message_response import ChatMessageResponse
    from .chat_message_type import ChatMessageType
    from .conversation_member import ConversationMember
    from .conversation_member_collection_response import ConversationMemberCollectionResponse
    from .deleted import Deleted
    from .drive_item import DriveItem
    from .drive_item_audio import DriveItemAudio
    from .drive_item_bundle import DriveItemBundle
    from .drive_item_deleted import DriveItemDeleted
    from .drive_item_file import DriveItemFile
    from .drive_item_file_system_info import DriveItemFileSystemInfo
    from .drive_item_folder import DriveItemFolder
    from .drive_item_image import DriveItemImage
    from .drive_item_location import DriveItemLocation
    from .drive_item_malware import DriveItemMalware
    from .drive_item_package import DriveItemPackage
    from .drive_item_pending_operations import DriveItemPendingOperations
    from .drive_item_photo import DriveItemPhoto
    from .drive_item_publication import DriveItemPublication
    from .drive_item_remote_item import DriveItemRemoteItem
    from .drive_item_root import DriveItemRoot
    from .drive_item_search_result import DriveItemSearchResult
    from .drive_item_shared import DriveItemShared
    from .drive_item_sharepoint_ids import DriveItemSharepointIds
    from .drive_item_special_folder import DriveItemSpecialFolder
    from .drive_item_video import DriveItemVideo
    from .empty_response import EmptyResponse
    from .entity import Entity
    from .event_message_detail import EventMessageDetail
    from .file import File
    from .file_hashes import FileHashes
    from .file_system_info import FileSystemInfo
    from .folder import Folder
    from .folder_view import FolderView
    from .geo_coordinates import GeoCoordinates
    from .geo_coordinates_altitude import GeoCoordinatesAltitude
    from .geo_coordinates_latitude import GeoCoordinatesLatitude
    from .geo_coordinates_longitude import GeoCoordinatesLongitude
    from .giphy_rating_type import GiphyRatingType
    from .hashes import Hashes
    from .identity import Identity
    from .identity_set import IdentitySet
    from .identity_set_application import IdentitySetApplication
    from .identity_set_device import IdentitySetDevice
    from .identity_set_user import IdentitySetUser
    from .image import Image
    from .item_body import ItemBody
    from .item_body_content_type import ItemBodyContentType
    from .item_reference import ItemReference
    from .item_reference_sharepoint_ids import ItemReferenceSharepointIds
    from .key_value_pair import KeyValuePair
    from .malware import Malware
    from .migration_mode import MigrationMode
    from .o_data_count_response import ODataCountResponse
    from .o_data_errors_error_details import ODataErrorsErrorDetails
    from .o_data_errors_inner_error import ODataErrorsInnerError
    from .o_data_errors_main_error import ODataErrorsMainError
    from .o_data_errors_o_data_error import ODataErrorsODataError
    from .oauth_scope import OauthScope
    from .package import Package
    from .pending_content_update import PendingContentUpdate
    from .pending_operations import PendingOperations
    from .pending_operations_pending_content_update import PendingOperationsPendingContentUpdate
    from .photo import Photo
    from .photo_exposure_denominator import PhotoExposureDenominator
    from .photo_exposure_numerator import PhotoExposureNumerator
    from .photo_f_number import PhotoFNumber
    from .photo_focal_length import PhotoFocalLength
    from .public_error import PublicError
    from .public_error_detail import PublicErrorDetail
    from .public_error_inner_error import PublicErrorInnerError
    from .public_inner_error import PublicInnerError
    from .publication_facet import PublicationFacet
    from .publication_facet_checked_out_by import PublicationFacetCheckedOutBy
    from .reference_numeric import ReferenceNumeric
    from .remote_item import RemoteItem
    from .remote_item_created_by import RemoteItemCreatedBy
    from .remote_item_file import RemoteItemFile
    from .remote_item_file_system_info import RemoteItemFileSystemInfo
    from .remote_item_folder import RemoteItemFolder
    from .remote_item_image import RemoteItemImage
    from .remote_item_last_modified_by import RemoteItemLastModifiedBy
    from .remote_item_package import RemoteItemPackage
    from .remote_item_parent_reference import RemoteItemParentReference
    from .remote_item_shared import RemoteItemShared
    from .remote_item_sharepoint_ids import RemoteItemSharepointIds
    from .remote_item_special_folder import RemoteItemSpecialFolder
    from .remote_item_video import RemoteItemVideo
    from .reply_with_quote_request import ReplyWithQuoteRequest
    from .reply_with_quote_request_reply_message import ReplyWithQuoteRequestReplyMessage
    from .root import Root
    from .search_result import SearchResult
    from .set_reaction_request import SetReactionRequest
    from .shared import Shared
    from .shared_owner import SharedOwner
    from .shared_shared_by import SharedSharedBy
    from .sharepoint_ids import SharepointIds
    from .special_folder import SpecialFolder
    from .team import Team
    from .team_fun_settings import TeamFunSettings
    from .team_fun_settings_giphy_content_rating import TeamFunSettingsGiphyContentRating
    from .team_guest_settings import TeamGuestSettings
    from .team_member_settings import TeamMemberSettings
    from .team_messaging_settings import TeamMessagingSettings
    from .team_specialization import TeamSpecialization
    from .team_summary import TeamSummary
    from .team_visibility import TeamVisibility
    from .team_visibility_type import TeamVisibilityType
    from .teams_app import TeamsApp
    from .teams_app_collection_response import TeamsAppCollectionResponse
    from .teams_app_distribution_method import TeamsAppDistributionMethod
    from .teams_tab import TeamsTab
    from .teams_tab_collection_response import TeamsTabCollectionResponse
    from .teams_tab_configuration import TeamsTabConfiguration
    from .teamwork_activity_topic import TeamworkActivityTopic
    from .teamwork_activity_topic_source import TeamworkActivityTopicSource
    from .teamwork_conversation_identity import TeamworkConversationIdentity
    from .teamwork_conversation_identity_conversation_identity_type import (
        TeamworkConversationIdentityConversationIdentityType,
    )
    from .teamwork_conversation_identity_type import TeamworkConversationIdentityType
    from .teamwork_hosted_content import TeamworkHostedContent
    from .teamwork_notification_recipient import TeamworkNotificationRecipient
    from .teamwork_tag import TeamworkTag
    from .teamwork_tag_collection_response import TeamworkTagCollectionResponse
    from .teamwork_tag_member import TeamworkTagMember
    from .teamwork_tag_member_collection_response import TeamworkTagMemberCollectionResponse
    from .teamwork_tag_tag_type import TeamworkTagTagType
    from .teamwork_tag_type import TeamworkTagType
    from .video import Video
    from .video_frame_rate import VideoFrameRate
_dynamic_imports: typing.Dict[str, str] = {
    "ActionResultPart": ".action_result_part",
    "ActionResultPartCollectionResponse": ".action_result_part_collection_response",
    "ActionResultPartError": ".action_result_part_error",
    "AddMembersRequest": ".add_members_request",
    "Album": ".album",
    "Audio": ".audio",
    "BaseCollectionPaginationCountResponse": ".base_collection_pagination_count_response",
    "BaseDeltaFunctionResponse": ".base_delta_function_response",
    "BaseItem": ".base_item",
    "BaseItemCreatedBy": ".base_item_created_by",
    "BaseItemLastModifiedBy": ".base_item_last_modified_by",
    "BaseItemParentReference": ".base_item_parent_reference",
    "BodyType": ".body_type",
    "Bundle": ".bundle",
    "BundleAlbum": ".bundle_album",
    "Channel": ".channel",
    "ChannelCollectionResponse": ".channel_collection_response",
    "ChannelIdentity": ".channel_identity",
    "ChannelLayoutType": ".channel_layout_type",
    "ChannelMembershipType": ".channel_membership_type",
    "ChannelMigrationMode": ".channel_migration_mode",
    "ChannelSummary": ".channel_summary",
    "ChatMessage": ".chat_message",
    "ChatMessageActions": ".chat_message_actions",
    "ChatMessageAttachment": ".chat_message_attachment",
    "ChatMessageChannelIdentity": ".chat_message_channel_identity",
    "ChatMessageCollectionResponse": ".chat_message_collection_response",
    "ChatMessageDeltaCollectionResponse": ".chat_message_delta_collection_response",
    "ChatMessageEventDetail": ".chat_message_event_detail",
    "ChatMessageFrom": ".chat_message_from",
    "ChatMessageFromIdentitySet": ".chat_message_from_identity_set",
    "ChatMessageHistoryItem": ".chat_message_history_item",
    "ChatMessageHistoryItemReaction": ".chat_message_history_item_reaction",
    "ChatMessageHostedContent": ".chat_message_hosted_content",
    "ChatMessageHostedContentCollectionResponse": ".chat_message_hosted_content_collection_response",
    "ChatMessageImportance": ".chat_message_importance",
    "ChatMessageMention": ".chat_message_mention",
    "ChatMessageMentionMentioned": ".chat_message_mention_mentioned",
    "ChatMessageMentionedIdentitySet": ".chat_message_mentioned_identity_set",
    "ChatMessageMentionedIdentitySetConversation": ".chat_message_mentioned_identity_set_conversation",
    "ChatMessagePolicyViolation": ".chat_message_policy_violation",
    "ChatMessagePolicyViolationDlpAction": ".chat_message_policy_violation_dlp_action",
    "ChatMessagePolicyViolationDlpActionTypes": ".chat_message_policy_violation_dlp_action_types",
    "ChatMessagePolicyViolationPolicyTip": ".chat_message_policy_violation_policy_tip",
    "ChatMessagePolicyViolationUserAction": ".chat_message_policy_violation_user_action",
    "ChatMessagePolicyViolationUserActionTypes": ".chat_message_policy_violation_user_action_types",
    "ChatMessagePolicyViolationVerdictDetails": ".chat_message_policy_violation_verdict_details",
    "ChatMessagePolicyViolationVerdictDetailsTypes": ".chat_message_policy_violation_verdict_details_types",
    "ChatMessageReaction": ".chat_message_reaction",
    "ChatMessageReactionIdentitySet": ".chat_message_reaction_identity_set",
    "ChatMessageResponse": ".chat_message_response",
    "ChatMessageType": ".chat_message_type",
    "ConversationMember": ".conversation_member",
    "ConversationMemberCollectionResponse": ".conversation_member_collection_response",
    "Deleted": ".deleted",
    "DriveItem": ".drive_item",
    "DriveItemAudio": ".drive_item_audio",
    "DriveItemBundle": ".drive_item_bundle",
    "DriveItemDeleted": ".drive_item_deleted",
    "DriveItemFile": ".drive_item_file",
    "DriveItemFileSystemInfo": ".drive_item_file_system_info",
    "DriveItemFolder": ".drive_item_folder",
    "DriveItemImage": ".drive_item_image",
    "DriveItemLocation": ".drive_item_location",
    "DriveItemMalware": ".drive_item_malware",
    "DriveItemPackage": ".drive_item_package",
    "DriveItemPendingOperations": ".drive_item_pending_operations",
    "DriveItemPhoto": ".drive_item_photo",
    "DriveItemPublication": ".drive_item_publication",
    "DriveItemRemoteItem": ".drive_item_remote_item",
    "DriveItemRoot": ".drive_item_root",
    "DriveItemSearchResult": ".drive_item_search_result",
    "DriveItemShared": ".drive_item_shared",
    "DriveItemSharepointIds": ".drive_item_sharepoint_ids",
    "DriveItemSpecialFolder": ".drive_item_special_folder",
    "DriveItemVideo": ".drive_item_video",
    "EmptyResponse": ".empty_response",
    "Entity": ".entity",
    "EventMessageDetail": ".event_message_detail",
    "File": ".file",
    "FileHashes": ".file_hashes",
    "FileSystemInfo": ".file_system_info",
    "Folder": ".folder",
    "FolderView": ".folder_view",
    "GeoCoordinates": ".geo_coordinates",
    "GeoCoordinatesAltitude": ".geo_coordinates_altitude",
    "GeoCoordinatesLatitude": ".geo_coordinates_latitude",
    "GeoCoordinatesLongitude": ".geo_coordinates_longitude",
    "GiphyRatingType": ".giphy_rating_type",
    "Hashes": ".hashes",
    "Identity": ".identity",
    "IdentitySet": ".identity_set",
    "IdentitySetApplication": ".identity_set_application",
    "IdentitySetDevice": ".identity_set_device",
    "IdentitySetUser": ".identity_set_user",
    "Image": ".image",
    "ItemBody": ".item_body",
    "ItemBodyContentType": ".item_body_content_type",
    "ItemReference": ".item_reference",
    "ItemReferenceSharepointIds": ".item_reference_sharepoint_ids",
    "KeyValuePair": ".key_value_pair",
    "Malware": ".malware",
    "MigrationMode": ".migration_mode",
    "ODataCountResponse": ".o_data_count_response",
    "ODataErrorsErrorDetails": ".o_data_errors_error_details",
    "ODataErrorsInnerError": ".o_data_errors_inner_error",
    "ODataErrorsMainError": ".o_data_errors_main_error",
    "ODataErrorsODataError": ".o_data_errors_o_data_error",
    "OauthScope": ".oauth_scope",
    "Package": ".package",
    "PendingContentUpdate": ".pending_content_update",
    "PendingOperations": ".pending_operations",
    "PendingOperationsPendingContentUpdate": ".pending_operations_pending_content_update",
    "Photo": ".photo",
    "PhotoExposureDenominator": ".photo_exposure_denominator",
    "PhotoExposureNumerator": ".photo_exposure_numerator",
    "PhotoFNumber": ".photo_f_number",
    "PhotoFocalLength": ".photo_focal_length",
    "PublicError": ".public_error",
    "PublicErrorDetail": ".public_error_detail",
    "PublicErrorInnerError": ".public_error_inner_error",
    "PublicInnerError": ".public_inner_error",
    "PublicationFacet": ".publication_facet",
    "PublicationFacetCheckedOutBy": ".publication_facet_checked_out_by",
    "ReferenceNumeric": ".reference_numeric",
    "RemoteItem": ".remote_item",
    "RemoteItemCreatedBy": ".remote_item_created_by",
    "RemoteItemFile": ".remote_item_file",
    "RemoteItemFileSystemInfo": ".remote_item_file_system_info",
    "RemoteItemFolder": ".remote_item_folder",
    "RemoteItemImage": ".remote_item_image",
    "RemoteItemLastModifiedBy": ".remote_item_last_modified_by",
    "RemoteItemPackage": ".remote_item_package",
    "RemoteItemParentReference": ".remote_item_parent_reference",
    "RemoteItemShared": ".remote_item_shared",
    "RemoteItemSharepointIds": ".remote_item_sharepoint_ids",
    "RemoteItemSpecialFolder": ".remote_item_special_folder",
    "RemoteItemVideo": ".remote_item_video",
    "ReplyWithQuoteRequest": ".reply_with_quote_request",
    "ReplyWithQuoteRequestReplyMessage": ".reply_with_quote_request_reply_message",
    "Root": ".root",
    "SearchResult": ".search_result",
    "SetReactionRequest": ".set_reaction_request",
    "Shared": ".shared",
    "SharedOwner": ".shared_owner",
    "SharedSharedBy": ".shared_shared_by",
    "SharepointIds": ".sharepoint_ids",
    "SpecialFolder": ".special_folder",
    "Team": ".team",
    "TeamFunSettings": ".team_fun_settings",
    "TeamFunSettingsGiphyContentRating": ".team_fun_settings_giphy_content_rating",
    "TeamGuestSettings": ".team_guest_settings",
    "TeamMemberSettings": ".team_member_settings",
    "TeamMessagingSettings": ".team_messaging_settings",
    "TeamSpecialization": ".team_specialization",
    "TeamSummary": ".team_summary",
    "TeamVisibility": ".team_visibility",
    "TeamVisibilityType": ".team_visibility_type",
    "TeamsApp": ".teams_app",
    "TeamsAppCollectionResponse": ".teams_app_collection_response",
    "TeamsAppDistributionMethod": ".teams_app_distribution_method",
    "TeamsTab": ".teams_tab",
    "TeamsTabCollectionResponse": ".teams_tab_collection_response",
    "TeamsTabConfiguration": ".teams_tab_configuration",
    "TeamworkActivityTopic": ".teamwork_activity_topic",
    "TeamworkActivityTopicSource": ".teamwork_activity_topic_source",
    "TeamworkConversationIdentity": ".teamwork_conversation_identity",
    "TeamworkConversationIdentityConversationIdentityType": ".teamwork_conversation_identity_conversation_identity_type",
    "TeamworkConversationIdentityType": ".teamwork_conversation_identity_type",
    "TeamworkHostedContent": ".teamwork_hosted_content",
    "TeamworkNotificationRecipient": ".teamwork_notification_recipient",
    "TeamworkTag": ".teamwork_tag",
    "TeamworkTagCollectionResponse": ".teamwork_tag_collection_response",
    "TeamworkTagMember": ".teamwork_tag_member",
    "TeamworkTagMemberCollectionResponse": ".teamwork_tag_member_collection_response",
    "TeamworkTagTagType": ".teamwork_tag_tag_type",
    "TeamworkTagType": ".teamwork_tag_type",
    "Video": ".video",
    "VideoFrameRate": ".video_frame_rate",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ActionResultPart",
    "ActionResultPartCollectionResponse",
    "ActionResultPartError",
    "AddMembersRequest",
    "Album",
    "Audio",
    "BaseCollectionPaginationCountResponse",
    "BaseDeltaFunctionResponse",
    "BaseItem",
    "BaseItemCreatedBy",
    "BaseItemLastModifiedBy",
    "BaseItemParentReference",
    "BodyType",
    "Bundle",
    "BundleAlbum",
    "Channel",
    "ChannelCollectionResponse",
    "ChannelIdentity",
    "ChannelLayoutType",
    "ChannelMembershipType",
    "ChannelMigrationMode",
    "ChannelSummary",
    "ChatMessage",
    "ChatMessageActions",
    "ChatMessageAttachment",
    "ChatMessageChannelIdentity",
    "ChatMessageCollectionResponse",
    "ChatMessageDeltaCollectionResponse",
    "ChatMessageEventDetail",
    "ChatMessageFrom",
    "ChatMessageFromIdentitySet",
    "ChatMessageHistoryItem",
    "ChatMessageHistoryItemReaction",
    "ChatMessageHostedContent",
    "ChatMessageHostedContentCollectionResponse",
    "ChatMessageImportance",
    "ChatMessageMention",
    "ChatMessageMentionMentioned",
    "ChatMessageMentionedIdentitySet",
    "ChatMessageMentionedIdentitySetConversation",
    "ChatMessagePolicyViolation",
    "ChatMessagePolicyViolationDlpAction",
    "ChatMessagePolicyViolationDlpActionTypes",
    "ChatMessagePolicyViolationPolicyTip",
    "ChatMessagePolicyViolationUserAction",
    "ChatMessagePolicyViolationUserActionTypes",
    "ChatMessagePolicyViolationVerdictDetails",
    "ChatMessagePolicyViolationVerdictDetailsTypes",
    "ChatMessageReaction",
    "ChatMessageReactionIdentitySet",
    "ChatMessageResponse",
    "ChatMessageType",
    "ConversationMember",
    "ConversationMemberCollectionResponse",
    "Deleted",
    "DriveItem",
    "DriveItemAudio",
    "DriveItemBundle",
    "DriveItemDeleted",
    "DriveItemFile",
    "DriveItemFileSystemInfo",
    "DriveItemFolder",
    "DriveItemImage",
    "DriveItemLocation",
    "DriveItemMalware",
    "DriveItemPackage",
    "DriveItemPendingOperations",
    "DriveItemPhoto",
    "DriveItemPublication",
    "DriveItemRemoteItem",
    "DriveItemRoot",
    "DriveItemSearchResult",
    "DriveItemShared",
    "DriveItemSharepointIds",
    "DriveItemSpecialFolder",
    "DriveItemVideo",
    "EmptyResponse",
    "Entity",
    "EventMessageDetail",
    "File",
    "FileHashes",
    "FileSystemInfo",
    "Folder",
    "FolderView",
    "GeoCoordinates",
    "GeoCoordinatesAltitude",
    "GeoCoordinatesLatitude",
    "GeoCoordinatesLongitude",
    "GiphyRatingType",
    "Hashes",
    "Identity",
    "IdentitySet",
    "IdentitySetApplication",
    "IdentitySetDevice",
    "IdentitySetUser",
    "Image",
    "ItemBody",
    "ItemBodyContentType",
    "ItemReference",
    "ItemReferenceSharepointIds",
    "KeyValuePair",
    "Malware",
    "MigrationMode",
    "ODataCountResponse",
    "ODataErrorsErrorDetails",
    "ODataErrorsInnerError",
    "ODataErrorsMainError",
    "ODataErrorsODataError",
    "OauthScope",
    "Package",
    "PendingContentUpdate",
    "PendingOperations",
    "PendingOperationsPendingContentUpdate",
    "Photo",
    "PhotoExposureDenominator",
    "PhotoExposureNumerator",
    "PhotoFNumber",
    "PhotoFocalLength",
    "PublicError",
    "PublicErrorDetail",
    "PublicErrorInnerError",
    "PublicInnerError",
    "PublicationFacet",
    "PublicationFacetCheckedOutBy",
    "ReferenceNumeric",
    "RemoteItem",
    "RemoteItemCreatedBy",
    "RemoteItemFile",
    "RemoteItemFileSystemInfo",
    "RemoteItemFolder",
    "RemoteItemImage",
    "RemoteItemLastModifiedBy",
    "RemoteItemPackage",
    "RemoteItemParentReference",
    "RemoteItemShared",
    "RemoteItemSharepointIds",
    "RemoteItemSpecialFolder",
    "RemoteItemVideo",
    "ReplyWithQuoteRequest",
    "ReplyWithQuoteRequestReplyMessage",
    "Root",
    "SearchResult",
    "SetReactionRequest",
    "Shared",
    "SharedOwner",
    "SharedSharedBy",
    "SharepointIds",
    "SpecialFolder",
    "Team",
    "TeamFunSettings",
    "TeamFunSettingsGiphyContentRating",
    "TeamGuestSettings",
    "TeamMemberSettings",
    "TeamMessagingSettings",
    "TeamSpecialization",
    "TeamSummary",
    "TeamVisibility",
    "TeamVisibilityType",
    "TeamsApp",
    "TeamsAppCollectionResponse",
    "TeamsAppDistributionMethod",
    "TeamsTab",
    "TeamsTabCollectionResponse",
    "TeamsTabConfiguration",
    "TeamworkActivityTopic",
    "TeamworkActivityTopicSource",
    "TeamworkConversationIdentity",
    "TeamworkConversationIdentityConversationIdentityType",
    "TeamworkConversationIdentityType",
    "TeamworkHostedContent",
    "TeamworkNotificationRecipient",
    "TeamworkTag",
    "TeamworkTagCollectionResponse",
    "TeamworkTagMember",
    "TeamworkTagMemberCollectionResponse",
    "TeamworkTagTagType",
    "TeamworkTagType",
    "Video",
    "VideoFrameRate",
]
