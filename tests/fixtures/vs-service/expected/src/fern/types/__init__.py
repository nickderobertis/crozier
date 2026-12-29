



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .discord_v1image import DiscordV1Image
    from .discord_v1list_images_request import DiscordV1ListImagesRequest
    from .discord_v1list_images_response import DiscordV1ListImagesResponse
    from .discord_v1list_messages_request import DiscordV1ListMessagesRequest
    from .discord_v1list_messages_response import DiscordV1ListMessagesResponse
    from .discord_v1message import DiscordV1Message
    from .donate_service_admin_list_all_purchases_request_limit import DonateServiceAdminListAllPurchasesRequestLimit
    from .donate_service_admin_list_pending_purchases_request_limit import (
        DonateServiceAdminListPendingPurchasesRequestLimit,
    )
    from .donate_service_list_wallets_request_limit import DonateServiceListWalletsRequestLimit
    from .donate_v1add_coins_request import DonateV1AddCoinsRequest
    from .donate_v1add_coins_request_amount import DonateV1AddCoinsRequestAmount
    from .donate_v1add_coins_response import DonateV1AddCoinsResponse
    from .donate_v1add_coins_response_coins import DonateV1AddCoinsResponseCoins
    from .donate_v1admin_get_player_balance_request import DonateV1AdminGetPlayerBalanceRequest
    from .donate_v1admin_get_player_balance_response import DonateV1AdminGetPlayerBalanceResponse
    from .donate_v1admin_get_player_balance_response_coins import DonateV1AdminGetPlayerBalanceResponseCoins
    from .donate_v1admin_list_all_purchases_request import DonateV1AdminListAllPurchasesRequest
    from .donate_v1admin_list_all_purchases_request_limit import DonateV1AdminListAllPurchasesRequestLimit
    from .donate_v1admin_list_all_purchases_response import DonateV1AdminListAllPurchasesResponse
    from .donate_v1admin_list_pending_purchases_request import DonateV1AdminListPendingPurchasesRequest
    from .donate_v1admin_list_pending_purchases_request_limit import DonateV1AdminListPendingPurchasesRequestLimit
    from .donate_v1admin_list_pending_purchases_response import DonateV1AdminListPendingPurchasesResponse
    from .donate_v1admin_list_purchases_request import DonateV1AdminListPurchasesRequest
    from .donate_v1admin_list_purchases_response import DonateV1AdminListPurchasesResponse
    from .donate_v1buy_item_request import DonateV1BuyItemRequest
    from .donate_v1buy_item_response import DonateV1BuyItemResponse
    from .donate_v1create_shop_item_response import DonateV1CreateShopItemResponse
    from .donate_v1deduct_coins_request import DonateV1DeductCoinsRequest
    from .donate_v1deduct_coins_request_amount import DonateV1DeductCoinsRequestAmount
    from .donate_v1deduct_coins_response import DonateV1DeductCoinsResponse
    from .donate_v1deduct_coins_response_coins import DonateV1DeductCoinsResponseCoins
    from .donate_v1delete_shop_item_request import DonateV1DeleteShopItemRequest
    from .donate_v1delete_shop_item_response import DonateV1DeleteShopItemResponse
    from .donate_v1get_my_balance_request import DonateV1GetMyBalanceRequest
    from .donate_v1get_my_balance_response import DonateV1GetMyBalanceResponse
    from .donate_v1get_my_balance_response_coins import DonateV1GetMyBalanceResponseCoins
    from .donate_v1item_type import DonateV1ItemType
    from .donate_v1kit_entry import DonateV1KitEntry
    from .donate_v1list_my_purchases_request import DonateV1ListMyPurchasesRequest
    from .donate_v1list_my_purchases_response import DonateV1ListMyPurchasesResponse
    from .donate_v1list_shop_items_request import DonateV1ListShopItemsRequest
    from .donate_v1list_shop_items_response import DonateV1ListShopItemsResponse
    from .donate_v1list_transactions_request import DonateV1ListTransactionsRequest
    from .donate_v1list_transactions_response import DonateV1ListTransactionsResponse
    from .donate_v1list_wallets_request import DonateV1ListWalletsRequest
    from .donate_v1list_wallets_request_limit import DonateV1ListWalletsRequestLimit
    from .donate_v1list_wallets_response import DonateV1ListWalletsResponse
    from .donate_v1mark_purchase_issued_request import DonateV1MarkPurchaseIssuedRequest
    from .donate_v1mark_purchase_issued_response import DonateV1MarkPurchaseIssuedResponse
    from .donate_v1privilege import DonateV1Privilege
    from .donate_v1purchase import DonateV1Purchase
    from .donate_v1purchase_base_price import DonateV1PurchaseBasePrice
    from .donate_v1purchase_price_paid import DonateV1PurchasePricePaid
    from .donate_v1refund_request import DonateV1RefundRequest
    from .donate_v1refund_response import DonateV1RefundResponse
    from .donate_v1shop_item import DonateV1ShopItem
    from .donate_v1shop_item_effective_price import DonateV1ShopItemEffectivePrice
    from .donate_v1shop_item_price import DonateV1ShopItemPrice
    from .donate_v1transaction import DonateV1Transaction
    from .donate_v1transaction_amount import DonateV1TransactionAmount
    from .donate_v1update_shop_item_request import DonateV1UpdateShopItemRequest
    from .donate_v1update_shop_item_request_price import DonateV1UpdateShopItemRequestPrice
    from .donate_v1update_shop_item_response import DonateV1UpdateShopItemResponse
    from .donate_v1wallet_balance import DonateV1WalletBalance
    from .donate_v1wallet_balance_coins import DonateV1WalletBalanceCoins
    from .google_protobuf_empty import GoogleProtobufEmpty
    from .google_protobuf_float_value import GoogleProtobufFloatValue
    from .google_protobuf_timestamp import GoogleProtobufTimestamp
    from .google_type_color import GoogleTypeColor
    from .hungergames_v1create_season_request import HungergamesV1CreateSeasonRequest
    from .hungergames_v1create_season_response import HungergamesV1CreateSeasonResponse
    from .hungergames_v1get_player_stats_request import HungergamesV1GetPlayerStatsRequest
    from .hungergames_v1get_player_stats_response import HungergamesV1GetPlayerStatsResponse
    from .hungergames_v1get_season_leaderboard_request import HungergamesV1GetSeasonLeaderboardRequest
    from .hungergames_v1get_season_leaderboard_response import HungergamesV1GetSeasonLeaderboardResponse
    from .hungergames_v1leaderboard_entry import HungergamesV1LeaderboardEntry
    from .hungergames_v1list_leaderboard_request import HungergamesV1ListLeaderboardRequest
    from .hungergames_v1list_leaderboard_response import HungergamesV1ListLeaderboardResponse
    from .hungergames_v1list_seasons_request import HungergamesV1ListSeasonsRequest
    from .hungergames_v1list_seasons_response import HungergamesV1ListSeasonsResponse
    from .hungergames_v1player_match_result import HungergamesV1PlayerMatchResult
    from .hungergames_v1record_match_response import HungergamesV1RecordMatchResponse
    from .hungergames_v1reset_season_response import HungergamesV1ResetSeasonResponse
    from .hungergames_v1season_info import HungergamesV1SeasonInfo
    from .hungergames_v1season_result_entry import HungergamesV1SeasonResultEntry
    from .hungergames_v1season_result_entry_reward_coins import HungergamesV1SeasonResultEntryRewardCoins
    from .hungergames_v1season_reward import HungergamesV1SeasonReward
    from .hungergames_v1season_reward_coins import HungergamesV1SeasonRewardCoins
    from .imperialpoint_v1get_point_request import ImperialpointV1GetPointRequest
    from .imperialpoint_v1imperial_point import ImperialpointV1ImperialPoint
    from .imperialpoint_v1imperial_point_bi_rate_per_hour import ImperialpointV1ImperialPointBiRatePerHour
    from .imperialpoint_v1list_points_request import ImperialpointV1ListPointsRequest
    from .imperialpoint_v1list_points_response import ImperialpointV1ListPointsResponse
    from .imperialpoint_v1point_control import ImperialpointV1PointControl
    from .imperialpoint_v1release_control_request import ImperialpointV1ReleaseControlRequest
    from .imperialpoint_v1set_control_request import ImperialpointV1SetControlRequest
    from .imperialpoint_v1update_point_request import ImperialpointV1UpdatePointRequest
    from .imperialpoint_v1update_point_request_bi_rate_per_hour import ImperialpointV1UpdatePointRequestBiRatePerHour
    from .kit_v1assign_kit_to_user_request import KitV1AssignKitToUserRequest
    from .kit_v1assign_kit_to_user_response import KitV1AssignKitToUserResponse
    from .kit_v1assignment import KitV1Assignment
    from .kit_v1get_available_kits_request import KitV1GetAvailableKitsRequest
    from .kit_v1get_available_kits_response import KitV1GetAvailableKitsResponse
    from .kit_v1list_user_assignments_request import KitV1ListUserAssignmentsRequest
    from .kit_v1list_user_assignments_response import KitV1ListUserAssignmentsResponse
    from .kitdef_v1kit_def import KitdefV1KitDef
    from .kitdef_v1kit_item import KitdefV1KitItem
    from .kitdef_v1list_kits_request import KitdefV1ListKitsRequest
    from .kitdef_v1list_kits_response import KitdefV1ListKitsResponse
    from .kitdef_v1rename_kit_request import KitdefV1RenameKitRequest
    from .kitdef_v1rename_kit_response import KitdefV1RenameKitResponse
    from .leaderboard_v1leaderboard_entry import LeaderboardV1LeaderboardEntry
    from .leaderboard_v1leaderboard_request import LeaderboardV1LeaderboardRequest
    from .leaderboard_v1leaderboard_request_leaderboard_filter import LeaderboardV1LeaderboardRequestLeaderboardFilter
    from .leaderboard_v1leaderboard_response import LeaderboardV1LeaderboardResponse
    from .mail_v1attachment import MailV1Attachment
    from .mail_v1attachment_coins import MailV1AttachmentCoins
    from .mail_v1attachment_item import MailV1AttachmentItem
    from .mail_v1claim_all_request import MailV1ClaimAllRequest
    from .mail_v1claim_all_response import MailV1ClaimAllResponse
    from .mail_v1claim_request import MailV1ClaimRequest
    from .mail_v1claim_response import MailV1ClaimResponse
    from .mail_v1coins_attachment import MailV1CoinsAttachment
    from .mail_v1coins_attachment_amount import MailV1CoinsAttachmentAmount
    from .mail_v1compose_kit_mail_response import MailV1ComposeKitMailResponse
    from .mail_v1compose_mail_response import MailV1ComposeMailResponse
    from .mail_v1item_attachment import MailV1ItemAttachment
    from .mail_v1item_attachment_type import MailV1ItemAttachmentType
    from .mail_v1list_mail_request import MailV1ListMailRequest
    from .mail_v1list_mail_response import MailV1ListMailResponse
    from .mail_v1mail import MailV1Mail
    from .mail_v1mail_state import MailV1MailState
    from .mail_v1mark_read_request import MailV1MarkReadRequest
    from .mail_v1mark_read_response import MailV1MarkReadResponse
    from .mail_v1revoke_mail_request import MailV1RevokeMailRequest
    from .mail_v1revoke_mail_response import MailV1RevokeMailResponse
    from .media_v1create_upload_urls_response import MediaV1CreateUploadUrlsResponse
    from .media_v1upload_purpose import MediaV1UploadPurpose
    from .media_v1upload_target import MediaV1UploadTarget
    from .media_v1upload_target_fields_entry import MediaV1UploadTargetFieldsEntry
    from .news_v1delete_news_request import NewsV1DeleteNewsRequest
    from .news_v1get_news_request import NewsV1GetNewsRequest
    from .news_v1list_news_request import NewsV1ListNewsRequest
    from .news_v1list_news_response import NewsV1ListNewsResponse
    from .news_v1mark_news_viewed_request import NewsV1MarkNewsViewedRequest
    from .news_v1mark_news_viewed_response import NewsV1MarkNewsViewedResponse
    from .news_v1mark_news_viewed_response_view_count import NewsV1MarkNewsViewedResponseViewCount
    from .news_v1news import NewsV1News
    from .news_v1news_view_count import NewsV1NewsViewCount
    from .notification_v1list_notifications_request import NotificationV1ListNotificationsRequest
    from .notification_v1list_notifications_response import NotificationV1ListNotificationsResponse
    from .notification_v1mark_as_read_request import NotificationV1MarkAsReadRequest
    from .notification_v1notification import NotificationV1Notification
    from .notification_v1notification_state import NotificationV1NotificationState
    from .progression_v1get_point_progress_request import ProgressionV1GetPointProgressRequest
    from .progression_v1get_preset_request import ProgressionV1GetPresetRequest
    from .progression_v1get_settlement_progress_request import ProgressionV1GetSettlementProgressRequest
    from .progression_v1get_tree_request import ProgressionV1GetTreeRequest
    from .progression_v1list_presets_request import ProgressionV1ListPresetsRequest
    from .progression_v1list_presets_response import ProgressionV1ListPresetsResponse
    from .progression_v1list_trees_request import ProgressionV1ListTreesRequest
    from .progression_v1list_trees_response import ProgressionV1ListTreesResponse
    from .progression_v1purchase_point_node_request import ProgressionV1PurchasePointNodeRequest
    from .progression_v1purchase_settlement_node_request import ProgressionV1PurchaseSettlementNodeRequest
    from .progression_v1purchased_node import ProgressionV1PurchasedNode
    from .progression_v1talent_edge import ProgressionV1TalentEdge
    from .progression_v1talent_node import ProgressionV1TalentNode
    from .progression_v1talent_node_cost_bi import ProgressionV1TalentNodeCostBi
    from .progression_v1talent_preset import ProgressionV1TalentPreset
    from .progression_v1talent_progress import ProgressionV1TalentProgress
    from .progression_v1talent_tree import ProgressionV1TalentTree
    from .progression_v1update_preset_request import ProgressionV1UpdatePresetRequest
    from .progression_v1update_tree_request import ProgressionV1UpdateTreeRequest
    from .referral_v1get_my_referral_code_response import ReferralV1GetMyReferralCodeResponse
    from .referral_v1get_my_referral_stats_response import ReferralV1GetMyReferralStatsResponse
    from .referral_v1get_my_referral_stats_response_total_coins_earned import (
        ReferralV1GetMyReferralStatsResponseTotalCoinsEarned,
    )
    from .referral_v1get_my_referral_stats_response_total_referrals import (
        ReferralV1GetMyReferralStatsResponseTotalReferrals,
    )
    from .rules_v1create_question_response import RulesV1CreateQuestionResponse
    from .rules_v1delete_question_request import RulesV1DeleteQuestionRequest
    from .rules_v1delete_question_response import RulesV1DeleteQuestionResponse
    from .rules_v1get_random_questions_request import RulesV1GetRandomQuestionsRequest
    from .rules_v1get_random_questions_response import RulesV1GetRandomQuestionsResponse
    from .rules_v1get_random_questions_response_question import RulesV1GetRandomQuestionsResponseQuestion
    from .rules_v1list_questions_request import RulesV1ListQuestionsRequest
    from .rules_v1list_questions_response import RulesV1ListQuestionsResponse
    from .rules_v1list_questions_response_question import RulesV1ListQuestionsResponseQuestion
    from .serverinfo_v1total_online_request import ServerinfoV1TotalOnlineRequest
    from .serverinfo_v1total_online_response import ServerinfoV1TotalOnlineResponse
    from .serverinfo_v1world_time_request import ServerinfoV1WorldTimeRequest
    from .serverinfo_v1world_time_response import ServerinfoV1WorldTimeResponse
    from .settlement_v1accept_invitation_request import SettlementV1AcceptInvitationRequest
    from .settlement_v1accept_invitation_response import SettlementV1AcceptInvitationResponse
    from .settlement_v1add_imperial_favor_request import SettlementV1AddImperialFavorRequest
    from .settlement_v1add_imperial_favor_request_amount import SettlementV1AddImperialFavorRequestAmount
    from .settlement_v1add_imperial_favor_response import SettlementV1AddImperialFavorResponse
    from .settlement_v1add_owner_request import SettlementV1AddOwnerRequest
    from .settlement_v1add_owner_response import SettlementV1AddOwnerResponse
    from .settlement_v1add_tag_to_settlement_request import SettlementV1AddTagToSettlementRequest
    from .settlement_v1add_tag_to_settlement_response import SettlementV1AddTagToSettlementResponse
    from .settlement_v1admin_update_settlement_request import SettlementV1AdminUpdateSettlementRequest
    from .settlement_v1admin_update_settlement_response import SettlementV1AdminUpdateSettlementResponse
    from .settlement_v1approve_join_request_request import SettlementV1ApproveJoinRequestRequest
    from .settlement_v1approve_join_request_response import SettlementV1ApproveJoinRequestResponse
    from .settlement_v1approve_request import SettlementV1ApproveRequest
    from .settlement_v1approve_response import SettlementV1ApproveResponse
    from .settlement_v1assign_role_request import SettlementV1AssignRoleRequest
    from .settlement_v1assign_role_response import SettlementV1AssignRoleResponse
    from .settlement_v1attachment import SettlementV1Attachment
    from .settlement_v1cancel_join_request_request import SettlementV1CancelJoinRequestRequest
    from .settlement_v1cancel_join_request_response import SettlementV1CancelJoinRequestResponse
    from .settlement_v1create_join_request_request import SettlementV1CreateJoinRequestRequest
    from .settlement_v1create_join_request_response import SettlementV1CreateJoinRequestResponse
    from .settlement_v1create_role_request import SettlementV1CreateRoleRequest
    from .settlement_v1create_role_response import SettlementV1CreateRoleResponse
    from .settlement_v1deduct_imperial_favor_request import SettlementV1DeductImperialFavorRequest
    from .settlement_v1deduct_imperial_favor_request_amount import SettlementV1DeductImperialFavorRequestAmount
    from .settlement_v1deduct_imperial_favor_response import SettlementV1DeductImperialFavorResponse
    from .settlement_v1delete_role_request import SettlementV1DeleteRoleRequest
    from .settlement_v1delete_role_response import SettlementV1DeleteRoleResponse
    from .settlement_v1delete_settlement_request import SettlementV1DeleteSettlementRequest
    from .settlement_v1delete_settlement_response import SettlementV1DeleteSettlementResponse
    from .settlement_v1delete_tag_request import SettlementV1DeleteTagRequest
    from .settlement_v1get_by_user_id_request import SettlementV1GetByUserIdRequest
    from .settlement_v1get_by_user_id_response import SettlementV1GetByUserIdResponse
    from .settlement_v1get_invitations_request import SettlementV1GetInvitationsRequest
    from .settlement_v1get_invitations_response import SettlementV1GetInvitationsResponse
    from .settlement_v1get_my_join_requests_request import SettlementV1GetMyJoinRequestsRequest
    from .settlement_v1get_my_join_requests_response import SettlementV1GetMyJoinRequestsResponse
    from .settlement_v1get_request import SettlementV1GetRequest
    from .settlement_v1get_response import SettlementV1GetResponse
    from .settlement_v1get_tag_request import SettlementV1GetTagRequest
    from .settlement_v1get_tags_by_ids_response import SettlementV1GetTagsByIdsResponse
    from .settlement_v1get_tags_request import SettlementV1GetTagsRequest
    from .settlement_v1get_tags_response import SettlementV1GetTagsResponse
    from .settlement_v1get_user_invitations_request import SettlementV1GetUserInvitationsRequest
    from .settlement_v1get_user_invitations_response import SettlementV1GetUserInvitationsResponse
    from .settlement_v1imperial_favor_log import SettlementV1ImperialFavorLog
    from .settlement_v1imperial_favor_log_amount import SettlementV1ImperialFavorLogAmount
    from .settlement_v1imperial_favor_log_created_at import SettlementV1ImperialFavorLogCreatedAt
    from .settlement_v1invitation import SettlementV1Invitation
    from .settlement_v1invite_member_request import SettlementV1InviteMemberRequest
    from .settlement_v1invite_member_response import SettlementV1InviteMemberResponse
    from .settlement_v1join_request import SettlementV1JoinRequest
    from .settlement_v1leave_settlement_request import SettlementV1LeaveSettlementRequest
    from .settlement_v1leave_settlement_response import SettlementV1LeaveSettlementResponse
    from .settlement_v1list_imperial_favor_logs_request import SettlementV1ListImperialFavorLogsRequest
    from .settlement_v1list_imperial_favor_logs_response import SettlementV1ListImperialFavorLogsResponse
    from .settlement_v1list_join_requests_request import SettlementV1ListJoinRequestsRequest
    from .settlement_v1list_join_requests_response import SettlementV1ListJoinRequestsResponse
    from .settlement_v1list_pending_request import SettlementV1ListPendingRequest
    from .settlement_v1list_pending_response import SettlementV1ListPendingResponse
    from .settlement_v1list_request import SettlementV1ListRequest
    from .settlement_v1list_response import SettlementV1ListResponse
    from .settlement_v1member import SettlementV1Member
    from .settlement_v1permission import SettlementV1Permission
    from .settlement_v1reject_invitation_request import SettlementV1RejectInvitationRequest
    from .settlement_v1reject_invitation_response import SettlementV1RejectInvitationResponse
    from .settlement_v1reject_join_request_request import SettlementV1RejectJoinRequestRequest
    from .settlement_v1reject_join_request_response import SettlementV1RejectJoinRequestResponse
    from .settlement_v1reject_request import SettlementV1RejectRequest
    from .settlement_v1reject_response import SettlementV1RejectResponse
    from .settlement_v1remove_member_request import SettlementV1RemoveMemberRequest
    from .settlement_v1remove_member_response import SettlementV1RemoveMemberResponse
    from .settlement_v1remove_owner_request import SettlementV1RemoveOwnerRequest
    from .settlement_v1remove_owner_response import SettlementV1RemoveOwnerResponse
    from .settlement_v1remove_tag_from_settlement_request import SettlementV1RemoveTagFromSettlementRequest
    from .settlement_v1remove_tag_from_settlement_response import SettlementV1RemoveTagFromSettlementResponse
    from .settlement_v1revoke_invitation_request import SettlementV1RevokeInvitationRequest
    from .settlement_v1revoke_invitation_response import SettlementV1RevokeInvitationResponse
    from .settlement_v1role import SettlementV1Role
    from .settlement_v1set_roles_enabled_request import SettlementV1SetRolesEnabledRequest
    from .settlement_v1set_roles_enabled_response import SettlementV1SetRolesEnabledResponse
    from .settlement_v1settlement import SettlementV1Settlement
    from .settlement_v1settlement_created_at import SettlementV1SettlementCreatedAt
    from .settlement_v1settlement_imperial_favor import SettlementV1SettlementImperialFavor
    from .settlement_v1settlement_tag import SettlementV1SettlementTag
    from .settlement_v1settlement_type import SettlementV1SettlementType
    from .settlement_v1settlement_updated_at import SettlementV1SettlementUpdatedAt
    from .settlement_v1submit_request_submit_attachment import SettlementV1SubmitRequestSubmitAttachment
    from .settlement_v1submit_request_type import SettlementV1SubmitRequestType
    from .settlement_v1submit_response import SettlementV1SubmitResponse
    from .settlement_v1tag_reference import SettlementV1TagReference
    from .settlement_v1transfer_imperial_favor_request import SettlementV1TransferImperialFavorRequest
    from .settlement_v1transfer_imperial_favor_request_amount import SettlementV1TransferImperialFavorRequestAmount
    from .settlement_v1transfer_imperial_favor_response import SettlementV1TransferImperialFavorResponse
    from .settlement_v1transfer_ownership_request import SettlementV1TransferOwnershipRequest
    from .settlement_v1transfer_ownership_response import SettlementV1TransferOwnershipResponse
    from .settlement_v1unassign_role_request import SettlementV1UnassignRoleRequest
    from .settlement_v1unassign_role_response import SettlementV1UnassignRoleResponse
    from .settlement_v1update_contact_info_request import SettlementV1UpdateContactInfoRequest
    from .settlement_v1update_contact_info_response import SettlementV1UpdateContactInfoResponse
    from .settlement_v1update_role_request import SettlementV1UpdateRoleRequest
    from .settlement_v1update_role_response import SettlementV1UpdateRoleResponse
    from .settlement_v1update_settlement_request import SettlementV1UpdateSettlementRequest
    from .settlement_v1update_settlement_request_update_attachment import (
        SettlementV1UpdateSettlementRequestUpdateAttachment,
    )
    from .settlement_v1update_settlement_response import SettlementV1UpdateSettlementResponse
    from .settlement_v1update_tag_request import SettlementV1UpdateTagRequest
    from .settlement_v1vector2 import SettlementV1Vector2
    from .settlement_v1verification_status_request import SettlementV1VerificationStatusRequest
    from .settlement_v1verification_status_response import SettlementV1VerificationStatusResponse
    from .stats_service_get_online_stats_request_started_at import StatsServiceGetOnlineStatsRequestStartedAt
    from .stats_v1online_stats_request import StatsV1OnlineStatsRequest
    from .stats_v1online_stats_request_started_at import StatsV1OnlineStatsRequestStartedAt
    from .stats_v1online_stats_request_stats_filter import StatsV1OnlineStatsRequestStatsFilter
    from .stats_v1online_stats_response import StatsV1OnlineStatsResponse
    from .stats_v1player_stats_request import StatsV1PlayerStatsRequest
    from .stats_v1player_stats_response import StatsV1PlayerStatsResponse
    from .stats_v1player_stats_response_last_online import StatsV1PlayerStatsResponseLastOnline
    from .trademarket_v1create_response import TrademarketV1CreateResponse
    from .user_v1batch_get_users_request import UserV1BatchGetUsersRequest
    from .user_v1batch_get_users_response import UserV1BatchGetUsersResponse
    from .user_v1change_nickname_request import UserV1ChangeNicknameRequest
    from .user_v1change_nickname_response import UserV1ChangeNicknameResponse
    from .user_v1get_user_request import UserV1GetUserRequest
    from .user_v1search_users_request import UserV1SearchUsersRequest
    from .user_v1search_users_response import UserV1SearchUsersResponse
    from .user_v1update_avatar_request import UserV1UpdateAvatarRequest
    from .user_v1user import UserV1User
    from .user_v1user_image import UserV1UserImage
    from .verification_v1answer import VerificationV1Answer
    from .verification_v1approve_request import VerificationV1ApproveRequest
    from .verification_v1approve_response import VerificationV1ApproveResponse
    from .verification_v1details_request import VerificationV1DetailsRequest
    from .verification_v1details_response import VerificationV1DetailsResponse
    from .verification_v1list_request import VerificationV1ListRequest
    from .verification_v1list_response import VerificationV1ListResponse
    from .verification_v1list_response_verify_user_request import VerificationV1ListResponseVerifyUserRequest
    from .verification_v1reject_request import VerificationV1RejectRequest
    from .verification_v1reject_request_reject_reason import VerificationV1RejectRequestRejectReason
    from .verification_v1reject_response import VerificationV1RejectResponse
    from .verification_v1submit_response import VerificationV1SubmitResponse
    from .verification_v1verify_status_by_name_request import VerificationV1VerifyStatusByNameRequest
    from .verification_v1verify_status_request import VerificationV1VerifyStatusRequest
    from .verification_v1verify_status_response import VerificationV1VerifyStatusResponse
_dynamic_imports: typing.Dict[str, str] = {
    "DiscordV1Image": ".discord_v1image",
    "DiscordV1ListImagesRequest": ".discord_v1list_images_request",
    "DiscordV1ListImagesResponse": ".discord_v1list_images_response",
    "DiscordV1ListMessagesRequest": ".discord_v1list_messages_request",
    "DiscordV1ListMessagesResponse": ".discord_v1list_messages_response",
    "DiscordV1Message": ".discord_v1message",
    "DonateServiceAdminListAllPurchasesRequestLimit": ".donate_service_admin_list_all_purchases_request_limit",
    "DonateServiceAdminListPendingPurchasesRequestLimit": ".donate_service_admin_list_pending_purchases_request_limit",
    "DonateServiceListWalletsRequestLimit": ".donate_service_list_wallets_request_limit",
    "DonateV1AddCoinsRequest": ".donate_v1add_coins_request",
    "DonateV1AddCoinsRequestAmount": ".donate_v1add_coins_request_amount",
    "DonateV1AddCoinsResponse": ".donate_v1add_coins_response",
    "DonateV1AddCoinsResponseCoins": ".donate_v1add_coins_response_coins",
    "DonateV1AdminGetPlayerBalanceRequest": ".donate_v1admin_get_player_balance_request",
    "DonateV1AdminGetPlayerBalanceResponse": ".donate_v1admin_get_player_balance_response",
    "DonateV1AdminGetPlayerBalanceResponseCoins": ".donate_v1admin_get_player_balance_response_coins",
    "DonateV1AdminListAllPurchasesRequest": ".donate_v1admin_list_all_purchases_request",
    "DonateV1AdminListAllPurchasesRequestLimit": ".donate_v1admin_list_all_purchases_request_limit",
    "DonateV1AdminListAllPurchasesResponse": ".donate_v1admin_list_all_purchases_response",
    "DonateV1AdminListPendingPurchasesRequest": ".donate_v1admin_list_pending_purchases_request",
    "DonateV1AdminListPendingPurchasesRequestLimit": ".donate_v1admin_list_pending_purchases_request_limit",
    "DonateV1AdminListPendingPurchasesResponse": ".donate_v1admin_list_pending_purchases_response",
    "DonateV1AdminListPurchasesRequest": ".donate_v1admin_list_purchases_request",
    "DonateV1AdminListPurchasesResponse": ".donate_v1admin_list_purchases_response",
    "DonateV1BuyItemRequest": ".donate_v1buy_item_request",
    "DonateV1BuyItemResponse": ".donate_v1buy_item_response",
    "DonateV1CreateShopItemResponse": ".donate_v1create_shop_item_response",
    "DonateV1DeductCoinsRequest": ".donate_v1deduct_coins_request",
    "DonateV1DeductCoinsRequestAmount": ".donate_v1deduct_coins_request_amount",
    "DonateV1DeductCoinsResponse": ".donate_v1deduct_coins_response",
    "DonateV1DeductCoinsResponseCoins": ".donate_v1deduct_coins_response_coins",
    "DonateV1DeleteShopItemRequest": ".donate_v1delete_shop_item_request",
    "DonateV1DeleteShopItemResponse": ".donate_v1delete_shop_item_response",
    "DonateV1GetMyBalanceRequest": ".donate_v1get_my_balance_request",
    "DonateV1GetMyBalanceResponse": ".donate_v1get_my_balance_response",
    "DonateV1GetMyBalanceResponseCoins": ".donate_v1get_my_balance_response_coins",
    "DonateV1ItemType": ".donate_v1item_type",
    "DonateV1KitEntry": ".donate_v1kit_entry",
    "DonateV1ListMyPurchasesRequest": ".donate_v1list_my_purchases_request",
    "DonateV1ListMyPurchasesResponse": ".donate_v1list_my_purchases_response",
    "DonateV1ListShopItemsRequest": ".donate_v1list_shop_items_request",
    "DonateV1ListShopItemsResponse": ".donate_v1list_shop_items_response",
    "DonateV1ListTransactionsRequest": ".donate_v1list_transactions_request",
    "DonateV1ListTransactionsResponse": ".donate_v1list_transactions_response",
    "DonateV1ListWalletsRequest": ".donate_v1list_wallets_request",
    "DonateV1ListWalletsRequestLimit": ".donate_v1list_wallets_request_limit",
    "DonateV1ListWalletsResponse": ".donate_v1list_wallets_response",
    "DonateV1MarkPurchaseIssuedRequest": ".donate_v1mark_purchase_issued_request",
    "DonateV1MarkPurchaseIssuedResponse": ".donate_v1mark_purchase_issued_response",
    "DonateV1Privilege": ".donate_v1privilege",
    "DonateV1Purchase": ".donate_v1purchase",
    "DonateV1PurchaseBasePrice": ".donate_v1purchase_base_price",
    "DonateV1PurchasePricePaid": ".donate_v1purchase_price_paid",
    "DonateV1RefundRequest": ".donate_v1refund_request",
    "DonateV1RefundResponse": ".donate_v1refund_response",
    "DonateV1ShopItem": ".donate_v1shop_item",
    "DonateV1ShopItemEffectivePrice": ".donate_v1shop_item_effective_price",
    "DonateV1ShopItemPrice": ".donate_v1shop_item_price",
    "DonateV1Transaction": ".donate_v1transaction",
    "DonateV1TransactionAmount": ".donate_v1transaction_amount",
    "DonateV1UpdateShopItemRequest": ".donate_v1update_shop_item_request",
    "DonateV1UpdateShopItemRequestPrice": ".donate_v1update_shop_item_request_price",
    "DonateV1UpdateShopItemResponse": ".donate_v1update_shop_item_response",
    "DonateV1WalletBalance": ".donate_v1wallet_balance",
    "DonateV1WalletBalanceCoins": ".donate_v1wallet_balance_coins",
    "GoogleProtobufEmpty": ".google_protobuf_empty",
    "GoogleProtobufFloatValue": ".google_protobuf_float_value",
    "GoogleProtobufTimestamp": ".google_protobuf_timestamp",
    "GoogleTypeColor": ".google_type_color",
    "HungergamesV1CreateSeasonRequest": ".hungergames_v1create_season_request",
    "HungergamesV1CreateSeasonResponse": ".hungergames_v1create_season_response",
    "HungergamesV1GetPlayerStatsRequest": ".hungergames_v1get_player_stats_request",
    "HungergamesV1GetPlayerStatsResponse": ".hungergames_v1get_player_stats_response",
    "HungergamesV1GetSeasonLeaderboardRequest": ".hungergames_v1get_season_leaderboard_request",
    "HungergamesV1GetSeasonLeaderboardResponse": ".hungergames_v1get_season_leaderboard_response",
    "HungergamesV1LeaderboardEntry": ".hungergames_v1leaderboard_entry",
    "HungergamesV1ListLeaderboardRequest": ".hungergames_v1list_leaderboard_request",
    "HungergamesV1ListLeaderboardResponse": ".hungergames_v1list_leaderboard_response",
    "HungergamesV1ListSeasonsRequest": ".hungergames_v1list_seasons_request",
    "HungergamesV1ListSeasonsResponse": ".hungergames_v1list_seasons_response",
    "HungergamesV1PlayerMatchResult": ".hungergames_v1player_match_result",
    "HungergamesV1RecordMatchResponse": ".hungergames_v1record_match_response",
    "HungergamesV1ResetSeasonResponse": ".hungergames_v1reset_season_response",
    "HungergamesV1SeasonInfo": ".hungergames_v1season_info",
    "HungergamesV1SeasonResultEntry": ".hungergames_v1season_result_entry",
    "HungergamesV1SeasonResultEntryRewardCoins": ".hungergames_v1season_result_entry_reward_coins",
    "HungergamesV1SeasonReward": ".hungergames_v1season_reward",
    "HungergamesV1SeasonRewardCoins": ".hungergames_v1season_reward_coins",
    "ImperialpointV1GetPointRequest": ".imperialpoint_v1get_point_request",
    "ImperialpointV1ImperialPoint": ".imperialpoint_v1imperial_point",
    "ImperialpointV1ImperialPointBiRatePerHour": ".imperialpoint_v1imperial_point_bi_rate_per_hour",
    "ImperialpointV1ListPointsRequest": ".imperialpoint_v1list_points_request",
    "ImperialpointV1ListPointsResponse": ".imperialpoint_v1list_points_response",
    "ImperialpointV1PointControl": ".imperialpoint_v1point_control",
    "ImperialpointV1ReleaseControlRequest": ".imperialpoint_v1release_control_request",
    "ImperialpointV1SetControlRequest": ".imperialpoint_v1set_control_request",
    "ImperialpointV1UpdatePointRequest": ".imperialpoint_v1update_point_request",
    "ImperialpointV1UpdatePointRequestBiRatePerHour": ".imperialpoint_v1update_point_request_bi_rate_per_hour",
    "KitV1AssignKitToUserRequest": ".kit_v1assign_kit_to_user_request",
    "KitV1AssignKitToUserResponse": ".kit_v1assign_kit_to_user_response",
    "KitV1Assignment": ".kit_v1assignment",
    "KitV1GetAvailableKitsRequest": ".kit_v1get_available_kits_request",
    "KitV1GetAvailableKitsResponse": ".kit_v1get_available_kits_response",
    "KitV1ListUserAssignmentsRequest": ".kit_v1list_user_assignments_request",
    "KitV1ListUserAssignmentsResponse": ".kit_v1list_user_assignments_response",
    "KitdefV1KitDef": ".kitdef_v1kit_def",
    "KitdefV1KitItem": ".kitdef_v1kit_item",
    "KitdefV1ListKitsRequest": ".kitdef_v1list_kits_request",
    "KitdefV1ListKitsResponse": ".kitdef_v1list_kits_response",
    "KitdefV1RenameKitRequest": ".kitdef_v1rename_kit_request",
    "KitdefV1RenameKitResponse": ".kitdef_v1rename_kit_response",
    "LeaderboardV1LeaderboardEntry": ".leaderboard_v1leaderboard_entry",
    "LeaderboardV1LeaderboardRequest": ".leaderboard_v1leaderboard_request",
    "LeaderboardV1LeaderboardRequestLeaderboardFilter": ".leaderboard_v1leaderboard_request_leaderboard_filter",
    "LeaderboardV1LeaderboardResponse": ".leaderboard_v1leaderboard_response",
    "MailV1Attachment": ".mail_v1attachment",
    "MailV1AttachmentCoins": ".mail_v1attachment_coins",
    "MailV1AttachmentItem": ".mail_v1attachment_item",
    "MailV1ClaimAllRequest": ".mail_v1claim_all_request",
    "MailV1ClaimAllResponse": ".mail_v1claim_all_response",
    "MailV1ClaimRequest": ".mail_v1claim_request",
    "MailV1ClaimResponse": ".mail_v1claim_response",
    "MailV1CoinsAttachment": ".mail_v1coins_attachment",
    "MailV1CoinsAttachmentAmount": ".mail_v1coins_attachment_amount",
    "MailV1ComposeKitMailResponse": ".mail_v1compose_kit_mail_response",
    "MailV1ComposeMailResponse": ".mail_v1compose_mail_response",
    "MailV1ItemAttachment": ".mail_v1item_attachment",
    "MailV1ItemAttachmentType": ".mail_v1item_attachment_type",
    "MailV1ListMailRequest": ".mail_v1list_mail_request",
    "MailV1ListMailResponse": ".mail_v1list_mail_response",
    "MailV1Mail": ".mail_v1mail",
    "MailV1MailState": ".mail_v1mail_state",
    "MailV1MarkReadRequest": ".mail_v1mark_read_request",
    "MailV1MarkReadResponse": ".mail_v1mark_read_response",
    "MailV1RevokeMailRequest": ".mail_v1revoke_mail_request",
    "MailV1RevokeMailResponse": ".mail_v1revoke_mail_response",
    "MediaV1CreateUploadUrlsResponse": ".media_v1create_upload_urls_response",
    "MediaV1UploadPurpose": ".media_v1upload_purpose",
    "MediaV1UploadTarget": ".media_v1upload_target",
    "MediaV1UploadTargetFieldsEntry": ".media_v1upload_target_fields_entry",
    "NewsV1DeleteNewsRequest": ".news_v1delete_news_request",
    "NewsV1GetNewsRequest": ".news_v1get_news_request",
    "NewsV1ListNewsRequest": ".news_v1list_news_request",
    "NewsV1ListNewsResponse": ".news_v1list_news_response",
    "NewsV1MarkNewsViewedRequest": ".news_v1mark_news_viewed_request",
    "NewsV1MarkNewsViewedResponse": ".news_v1mark_news_viewed_response",
    "NewsV1MarkNewsViewedResponseViewCount": ".news_v1mark_news_viewed_response_view_count",
    "NewsV1News": ".news_v1news",
    "NewsV1NewsViewCount": ".news_v1news_view_count",
    "NotificationV1ListNotificationsRequest": ".notification_v1list_notifications_request",
    "NotificationV1ListNotificationsResponse": ".notification_v1list_notifications_response",
    "NotificationV1MarkAsReadRequest": ".notification_v1mark_as_read_request",
    "NotificationV1Notification": ".notification_v1notification",
    "NotificationV1NotificationState": ".notification_v1notification_state",
    "ProgressionV1GetPointProgressRequest": ".progression_v1get_point_progress_request",
    "ProgressionV1GetPresetRequest": ".progression_v1get_preset_request",
    "ProgressionV1GetSettlementProgressRequest": ".progression_v1get_settlement_progress_request",
    "ProgressionV1GetTreeRequest": ".progression_v1get_tree_request",
    "ProgressionV1ListPresetsRequest": ".progression_v1list_presets_request",
    "ProgressionV1ListPresetsResponse": ".progression_v1list_presets_response",
    "ProgressionV1ListTreesRequest": ".progression_v1list_trees_request",
    "ProgressionV1ListTreesResponse": ".progression_v1list_trees_response",
    "ProgressionV1PurchasePointNodeRequest": ".progression_v1purchase_point_node_request",
    "ProgressionV1PurchaseSettlementNodeRequest": ".progression_v1purchase_settlement_node_request",
    "ProgressionV1PurchasedNode": ".progression_v1purchased_node",
    "ProgressionV1TalentEdge": ".progression_v1talent_edge",
    "ProgressionV1TalentNode": ".progression_v1talent_node",
    "ProgressionV1TalentNodeCostBi": ".progression_v1talent_node_cost_bi",
    "ProgressionV1TalentPreset": ".progression_v1talent_preset",
    "ProgressionV1TalentProgress": ".progression_v1talent_progress",
    "ProgressionV1TalentTree": ".progression_v1talent_tree",
    "ProgressionV1UpdatePresetRequest": ".progression_v1update_preset_request",
    "ProgressionV1UpdateTreeRequest": ".progression_v1update_tree_request",
    "ReferralV1GetMyReferralCodeResponse": ".referral_v1get_my_referral_code_response",
    "ReferralV1GetMyReferralStatsResponse": ".referral_v1get_my_referral_stats_response",
    "ReferralV1GetMyReferralStatsResponseTotalCoinsEarned": ".referral_v1get_my_referral_stats_response_total_coins_earned",
    "ReferralV1GetMyReferralStatsResponseTotalReferrals": ".referral_v1get_my_referral_stats_response_total_referrals",
    "RulesV1CreateQuestionResponse": ".rules_v1create_question_response",
    "RulesV1DeleteQuestionRequest": ".rules_v1delete_question_request",
    "RulesV1DeleteQuestionResponse": ".rules_v1delete_question_response",
    "RulesV1GetRandomQuestionsRequest": ".rules_v1get_random_questions_request",
    "RulesV1GetRandomQuestionsResponse": ".rules_v1get_random_questions_response",
    "RulesV1GetRandomQuestionsResponseQuestion": ".rules_v1get_random_questions_response_question",
    "RulesV1ListQuestionsRequest": ".rules_v1list_questions_request",
    "RulesV1ListQuestionsResponse": ".rules_v1list_questions_response",
    "RulesV1ListQuestionsResponseQuestion": ".rules_v1list_questions_response_question",
    "ServerinfoV1TotalOnlineRequest": ".serverinfo_v1total_online_request",
    "ServerinfoV1TotalOnlineResponse": ".serverinfo_v1total_online_response",
    "ServerinfoV1WorldTimeRequest": ".serverinfo_v1world_time_request",
    "ServerinfoV1WorldTimeResponse": ".serverinfo_v1world_time_response",
    "SettlementV1AcceptInvitationRequest": ".settlement_v1accept_invitation_request",
    "SettlementV1AcceptInvitationResponse": ".settlement_v1accept_invitation_response",
    "SettlementV1AddImperialFavorRequest": ".settlement_v1add_imperial_favor_request",
    "SettlementV1AddImperialFavorRequestAmount": ".settlement_v1add_imperial_favor_request_amount",
    "SettlementV1AddImperialFavorResponse": ".settlement_v1add_imperial_favor_response",
    "SettlementV1AddOwnerRequest": ".settlement_v1add_owner_request",
    "SettlementV1AddOwnerResponse": ".settlement_v1add_owner_response",
    "SettlementV1AddTagToSettlementRequest": ".settlement_v1add_tag_to_settlement_request",
    "SettlementV1AddTagToSettlementResponse": ".settlement_v1add_tag_to_settlement_response",
    "SettlementV1AdminUpdateSettlementRequest": ".settlement_v1admin_update_settlement_request",
    "SettlementV1AdminUpdateSettlementResponse": ".settlement_v1admin_update_settlement_response",
    "SettlementV1ApproveJoinRequestRequest": ".settlement_v1approve_join_request_request",
    "SettlementV1ApproveJoinRequestResponse": ".settlement_v1approve_join_request_response",
    "SettlementV1ApproveRequest": ".settlement_v1approve_request",
    "SettlementV1ApproveResponse": ".settlement_v1approve_response",
    "SettlementV1AssignRoleRequest": ".settlement_v1assign_role_request",
    "SettlementV1AssignRoleResponse": ".settlement_v1assign_role_response",
    "SettlementV1Attachment": ".settlement_v1attachment",
    "SettlementV1CancelJoinRequestRequest": ".settlement_v1cancel_join_request_request",
    "SettlementV1CancelJoinRequestResponse": ".settlement_v1cancel_join_request_response",
    "SettlementV1CreateJoinRequestRequest": ".settlement_v1create_join_request_request",
    "SettlementV1CreateJoinRequestResponse": ".settlement_v1create_join_request_response",
    "SettlementV1CreateRoleRequest": ".settlement_v1create_role_request",
    "SettlementV1CreateRoleResponse": ".settlement_v1create_role_response",
    "SettlementV1DeductImperialFavorRequest": ".settlement_v1deduct_imperial_favor_request",
    "SettlementV1DeductImperialFavorRequestAmount": ".settlement_v1deduct_imperial_favor_request_amount",
    "SettlementV1DeductImperialFavorResponse": ".settlement_v1deduct_imperial_favor_response",
    "SettlementV1DeleteRoleRequest": ".settlement_v1delete_role_request",
    "SettlementV1DeleteRoleResponse": ".settlement_v1delete_role_response",
    "SettlementV1DeleteSettlementRequest": ".settlement_v1delete_settlement_request",
    "SettlementV1DeleteSettlementResponse": ".settlement_v1delete_settlement_response",
    "SettlementV1DeleteTagRequest": ".settlement_v1delete_tag_request",
    "SettlementV1GetByUserIdRequest": ".settlement_v1get_by_user_id_request",
    "SettlementV1GetByUserIdResponse": ".settlement_v1get_by_user_id_response",
    "SettlementV1GetInvitationsRequest": ".settlement_v1get_invitations_request",
    "SettlementV1GetInvitationsResponse": ".settlement_v1get_invitations_response",
    "SettlementV1GetMyJoinRequestsRequest": ".settlement_v1get_my_join_requests_request",
    "SettlementV1GetMyJoinRequestsResponse": ".settlement_v1get_my_join_requests_response",
    "SettlementV1GetRequest": ".settlement_v1get_request",
    "SettlementV1GetResponse": ".settlement_v1get_response",
    "SettlementV1GetTagRequest": ".settlement_v1get_tag_request",
    "SettlementV1GetTagsByIdsResponse": ".settlement_v1get_tags_by_ids_response",
    "SettlementV1GetTagsRequest": ".settlement_v1get_tags_request",
    "SettlementV1GetTagsResponse": ".settlement_v1get_tags_response",
    "SettlementV1GetUserInvitationsRequest": ".settlement_v1get_user_invitations_request",
    "SettlementV1GetUserInvitationsResponse": ".settlement_v1get_user_invitations_response",
    "SettlementV1ImperialFavorLog": ".settlement_v1imperial_favor_log",
    "SettlementV1ImperialFavorLogAmount": ".settlement_v1imperial_favor_log_amount",
    "SettlementV1ImperialFavorLogCreatedAt": ".settlement_v1imperial_favor_log_created_at",
    "SettlementV1Invitation": ".settlement_v1invitation",
    "SettlementV1InviteMemberRequest": ".settlement_v1invite_member_request",
    "SettlementV1InviteMemberResponse": ".settlement_v1invite_member_response",
    "SettlementV1JoinRequest": ".settlement_v1join_request",
    "SettlementV1LeaveSettlementRequest": ".settlement_v1leave_settlement_request",
    "SettlementV1LeaveSettlementResponse": ".settlement_v1leave_settlement_response",
    "SettlementV1ListImperialFavorLogsRequest": ".settlement_v1list_imperial_favor_logs_request",
    "SettlementV1ListImperialFavorLogsResponse": ".settlement_v1list_imperial_favor_logs_response",
    "SettlementV1ListJoinRequestsRequest": ".settlement_v1list_join_requests_request",
    "SettlementV1ListJoinRequestsResponse": ".settlement_v1list_join_requests_response",
    "SettlementV1ListPendingRequest": ".settlement_v1list_pending_request",
    "SettlementV1ListPendingResponse": ".settlement_v1list_pending_response",
    "SettlementV1ListRequest": ".settlement_v1list_request",
    "SettlementV1ListResponse": ".settlement_v1list_response",
    "SettlementV1Member": ".settlement_v1member",
    "SettlementV1Permission": ".settlement_v1permission",
    "SettlementV1RejectInvitationRequest": ".settlement_v1reject_invitation_request",
    "SettlementV1RejectInvitationResponse": ".settlement_v1reject_invitation_response",
    "SettlementV1RejectJoinRequestRequest": ".settlement_v1reject_join_request_request",
    "SettlementV1RejectJoinRequestResponse": ".settlement_v1reject_join_request_response",
    "SettlementV1RejectRequest": ".settlement_v1reject_request",
    "SettlementV1RejectResponse": ".settlement_v1reject_response",
    "SettlementV1RemoveMemberRequest": ".settlement_v1remove_member_request",
    "SettlementV1RemoveMemberResponse": ".settlement_v1remove_member_response",
    "SettlementV1RemoveOwnerRequest": ".settlement_v1remove_owner_request",
    "SettlementV1RemoveOwnerResponse": ".settlement_v1remove_owner_response",
    "SettlementV1RemoveTagFromSettlementRequest": ".settlement_v1remove_tag_from_settlement_request",
    "SettlementV1RemoveTagFromSettlementResponse": ".settlement_v1remove_tag_from_settlement_response",
    "SettlementV1RevokeInvitationRequest": ".settlement_v1revoke_invitation_request",
    "SettlementV1RevokeInvitationResponse": ".settlement_v1revoke_invitation_response",
    "SettlementV1Role": ".settlement_v1role",
    "SettlementV1SetRolesEnabledRequest": ".settlement_v1set_roles_enabled_request",
    "SettlementV1SetRolesEnabledResponse": ".settlement_v1set_roles_enabled_response",
    "SettlementV1Settlement": ".settlement_v1settlement",
    "SettlementV1SettlementCreatedAt": ".settlement_v1settlement_created_at",
    "SettlementV1SettlementImperialFavor": ".settlement_v1settlement_imperial_favor",
    "SettlementV1SettlementTag": ".settlement_v1settlement_tag",
    "SettlementV1SettlementType": ".settlement_v1settlement_type",
    "SettlementV1SettlementUpdatedAt": ".settlement_v1settlement_updated_at",
    "SettlementV1SubmitRequestSubmitAttachment": ".settlement_v1submit_request_submit_attachment",
    "SettlementV1SubmitRequestType": ".settlement_v1submit_request_type",
    "SettlementV1SubmitResponse": ".settlement_v1submit_response",
    "SettlementV1TagReference": ".settlement_v1tag_reference",
    "SettlementV1TransferImperialFavorRequest": ".settlement_v1transfer_imperial_favor_request",
    "SettlementV1TransferImperialFavorRequestAmount": ".settlement_v1transfer_imperial_favor_request_amount",
    "SettlementV1TransferImperialFavorResponse": ".settlement_v1transfer_imperial_favor_response",
    "SettlementV1TransferOwnershipRequest": ".settlement_v1transfer_ownership_request",
    "SettlementV1TransferOwnershipResponse": ".settlement_v1transfer_ownership_response",
    "SettlementV1UnassignRoleRequest": ".settlement_v1unassign_role_request",
    "SettlementV1UnassignRoleResponse": ".settlement_v1unassign_role_response",
    "SettlementV1UpdateContactInfoRequest": ".settlement_v1update_contact_info_request",
    "SettlementV1UpdateContactInfoResponse": ".settlement_v1update_contact_info_response",
    "SettlementV1UpdateRoleRequest": ".settlement_v1update_role_request",
    "SettlementV1UpdateRoleResponse": ".settlement_v1update_role_response",
    "SettlementV1UpdateSettlementRequest": ".settlement_v1update_settlement_request",
    "SettlementV1UpdateSettlementRequestUpdateAttachment": ".settlement_v1update_settlement_request_update_attachment",
    "SettlementV1UpdateSettlementResponse": ".settlement_v1update_settlement_response",
    "SettlementV1UpdateTagRequest": ".settlement_v1update_tag_request",
    "SettlementV1Vector2": ".settlement_v1vector2",
    "SettlementV1VerificationStatusRequest": ".settlement_v1verification_status_request",
    "SettlementV1VerificationStatusResponse": ".settlement_v1verification_status_response",
    "StatsServiceGetOnlineStatsRequestStartedAt": ".stats_service_get_online_stats_request_started_at",
    "StatsV1OnlineStatsRequest": ".stats_v1online_stats_request",
    "StatsV1OnlineStatsRequestStartedAt": ".stats_v1online_stats_request_started_at",
    "StatsV1OnlineStatsRequestStatsFilter": ".stats_v1online_stats_request_stats_filter",
    "StatsV1OnlineStatsResponse": ".stats_v1online_stats_response",
    "StatsV1PlayerStatsRequest": ".stats_v1player_stats_request",
    "StatsV1PlayerStatsResponse": ".stats_v1player_stats_response",
    "StatsV1PlayerStatsResponseLastOnline": ".stats_v1player_stats_response_last_online",
    "TrademarketV1CreateResponse": ".trademarket_v1create_response",
    "UserV1BatchGetUsersRequest": ".user_v1batch_get_users_request",
    "UserV1BatchGetUsersResponse": ".user_v1batch_get_users_response",
    "UserV1ChangeNicknameRequest": ".user_v1change_nickname_request",
    "UserV1ChangeNicknameResponse": ".user_v1change_nickname_response",
    "UserV1GetUserRequest": ".user_v1get_user_request",
    "UserV1SearchUsersRequest": ".user_v1search_users_request",
    "UserV1SearchUsersResponse": ".user_v1search_users_response",
    "UserV1UpdateAvatarRequest": ".user_v1update_avatar_request",
    "UserV1User": ".user_v1user",
    "UserV1UserImage": ".user_v1user_image",
    "VerificationV1Answer": ".verification_v1answer",
    "VerificationV1ApproveRequest": ".verification_v1approve_request",
    "VerificationV1ApproveResponse": ".verification_v1approve_response",
    "VerificationV1DetailsRequest": ".verification_v1details_request",
    "VerificationV1DetailsResponse": ".verification_v1details_response",
    "VerificationV1ListRequest": ".verification_v1list_request",
    "VerificationV1ListResponse": ".verification_v1list_response",
    "VerificationV1ListResponseVerifyUserRequest": ".verification_v1list_response_verify_user_request",
    "VerificationV1RejectRequest": ".verification_v1reject_request",
    "VerificationV1RejectRequestRejectReason": ".verification_v1reject_request_reject_reason",
    "VerificationV1RejectResponse": ".verification_v1reject_response",
    "VerificationV1SubmitResponse": ".verification_v1submit_response",
    "VerificationV1VerifyStatusByNameRequest": ".verification_v1verify_status_by_name_request",
    "VerificationV1VerifyStatusRequest": ".verification_v1verify_status_request",
    "VerificationV1VerifyStatusResponse": ".verification_v1verify_status_response",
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
    "DiscordV1Image",
    "DiscordV1ListImagesRequest",
    "DiscordV1ListImagesResponse",
    "DiscordV1ListMessagesRequest",
    "DiscordV1ListMessagesResponse",
    "DiscordV1Message",
    "DonateServiceAdminListAllPurchasesRequestLimit",
    "DonateServiceAdminListPendingPurchasesRequestLimit",
    "DonateServiceListWalletsRequestLimit",
    "DonateV1AddCoinsRequest",
    "DonateV1AddCoinsRequestAmount",
    "DonateV1AddCoinsResponse",
    "DonateV1AddCoinsResponseCoins",
    "DonateV1AdminGetPlayerBalanceRequest",
    "DonateV1AdminGetPlayerBalanceResponse",
    "DonateV1AdminGetPlayerBalanceResponseCoins",
    "DonateV1AdminListAllPurchasesRequest",
    "DonateV1AdminListAllPurchasesRequestLimit",
    "DonateV1AdminListAllPurchasesResponse",
    "DonateV1AdminListPendingPurchasesRequest",
    "DonateV1AdminListPendingPurchasesRequestLimit",
    "DonateV1AdminListPendingPurchasesResponse",
    "DonateV1AdminListPurchasesRequest",
    "DonateV1AdminListPurchasesResponse",
    "DonateV1BuyItemRequest",
    "DonateV1BuyItemResponse",
    "DonateV1CreateShopItemResponse",
    "DonateV1DeductCoinsRequest",
    "DonateV1DeductCoinsRequestAmount",
    "DonateV1DeductCoinsResponse",
    "DonateV1DeductCoinsResponseCoins",
    "DonateV1DeleteShopItemRequest",
    "DonateV1DeleteShopItemResponse",
    "DonateV1GetMyBalanceRequest",
    "DonateV1GetMyBalanceResponse",
    "DonateV1GetMyBalanceResponseCoins",
    "DonateV1ItemType",
    "DonateV1KitEntry",
    "DonateV1ListMyPurchasesRequest",
    "DonateV1ListMyPurchasesResponse",
    "DonateV1ListShopItemsRequest",
    "DonateV1ListShopItemsResponse",
    "DonateV1ListTransactionsRequest",
    "DonateV1ListTransactionsResponse",
    "DonateV1ListWalletsRequest",
    "DonateV1ListWalletsRequestLimit",
    "DonateV1ListWalletsResponse",
    "DonateV1MarkPurchaseIssuedRequest",
    "DonateV1MarkPurchaseIssuedResponse",
    "DonateV1Privilege",
    "DonateV1Purchase",
    "DonateV1PurchaseBasePrice",
    "DonateV1PurchasePricePaid",
    "DonateV1RefundRequest",
    "DonateV1RefundResponse",
    "DonateV1ShopItem",
    "DonateV1ShopItemEffectivePrice",
    "DonateV1ShopItemPrice",
    "DonateV1Transaction",
    "DonateV1TransactionAmount",
    "DonateV1UpdateShopItemRequest",
    "DonateV1UpdateShopItemRequestPrice",
    "DonateV1UpdateShopItemResponse",
    "DonateV1WalletBalance",
    "DonateV1WalletBalanceCoins",
    "GoogleProtobufEmpty",
    "GoogleProtobufFloatValue",
    "GoogleProtobufTimestamp",
    "GoogleTypeColor",
    "HungergamesV1CreateSeasonRequest",
    "HungergamesV1CreateSeasonResponse",
    "HungergamesV1GetPlayerStatsRequest",
    "HungergamesV1GetPlayerStatsResponse",
    "HungergamesV1GetSeasonLeaderboardRequest",
    "HungergamesV1GetSeasonLeaderboardResponse",
    "HungergamesV1LeaderboardEntry",
    "HungergamesV1ListLeaderboardRequest",
    "HungergamesV1ListLeaderboardResponse",
    "HungergamesV1ListSeasonsRequest",
    "HungergamesV1ListSeasonsResponse",
    "HungergamesV1PlayerMatchResult",
    "HungergamesV1RecordMatchResponse",
    "HungergamesV1ResetSeasonResponse",
    "HungergamesV1SeasonInfo",
    "HungergamesV1SeasonResultEntry",
    "HungergamesV1SeasonResultEntryRewardCoins",
    "HungergamesV1SeasonReward",
    "HungergamesV1SeasonRewardCoins",
    "ImperialpointV1GetPointRequest",
    "ImperialpointV1ImperialPoint",
    "ImperialpointV1ImperialPointBiRatePerHour",
    "ImperialpointV1ListPointsRequest",
    "ImperialpointV1ListPointsResponse",
    "ImperialpointV1PointControl",
    "ImperialpointV1ReleaseControlRequest",
    "ImperialpointV1SetControlRequest",
    "ImperialpointV1UpdatePointRequest",
    "ImperialpointV1UpdatePointRequestBiRatePerHour",
    "KitV1AssignKitToUserRequest",
    "KitV1AssignKitToUserResponse",
    "KitV1Assignment",
    "KitV1GetAvailableKitsRequest",
    "KitV1GetAvailableKitsResponse",
    "KitV1ListUserAssignmentsRequest",
    "KitV1ListUserAssignmentsResponse",
    "KitdefV1KitDef",
    "KitdefV1KitItem",
    "KitdefV1ListKitsRequest",
    "KitdefV1ListKitsResponse",
    "KitdefV1RenameKitRequest",
    "KitdefV1RenameKitResponse",
    "LeaderboardV1LeaderboardEntry",
    "LeaderboardV1LeaderboardRequest",
    "LeaderboardV1LeaderboardRequestLeaderboardFilter",
    "LeaderboardV1LeaderboardResponse",
    "MailV1Attachment",
    "MailV1AttachmentCoins",
    "MailV1AttachmentItem",
    "MailV1ClaimAllRequest",
    "MailV1ClaimAllResponse",
    "MailV1ClaimRequest",
    "MailV1ClaimResponse",
    "MailV1CoinsAttachment",
    "MailV1CoinsAttachmentAmount",
    "MailV1ComposeKitMailResponse",
    "MailV1ComposeMailResponse",
    "MailV1ItemAttachment",
    "MailV1ItemAttachmentType",
    "MailV1ListMailRequest",
    "MailV1ListMailResponse",
    "MailV1Mail",
    "MailV1MailState",
    "MailV1MarkReadRequest",
    "MailV1MarkReadResponse",
    "MailV1RevokeMailRequest",
    "MailV1RevokeMailResponse",
    "MediaV1CreateUploadUrlsResponse",
    "MediaV1UploadPurpose",
    "MediaV1UploadTarget",
    "MediaV1UploadTargetFieldsEntry",
    "NewsV1DeleteNewsRequest",
    "NewsV1GetNewsRequest",
    "NewsV1ListNewsRequest",
    "NewsV1ListNewsResponse",
    "NewsV1MarkNewsViewedRequest",
    "NewsV1MarkNewsViewedResponse",
    "NewsV1MarkNewsViewedResponseViewCount",
    "NewsV1News",
    "NewsV1NewsViewCount",
    "NotificationV1ListNotificationsRequest",
    "NotificationV1ListNotificationsResponse",
    "NotificationV1MarkAsReadRequest",
    "NotificationV1Notification",
    "NotificationV1NotificationState",
    "ProgressionV1GetPointProgressRequest",
    "ProgressionV1GetPresetRequest",
    "ProgressionV1GetSettlementProgressRequest",
    "ProgressionV1GetTreeRequest",
    "ProgressionV1ListPresetsRequest",
    "ProgressionV1ListPresetsResponse",
    "ProgressionV1ListTreesRequest",
    "ProgressionV1ListTreesResponse",
    "ProgressionV1PurchasePointNodeRequest",
    "ProgressionV1PurchaseSettlementNodeRequest",
    "ProgressionV1PurchasedNode",
    "ProgressionV1TalentEdge",
    "ProgressionV1TalentNode",
    "ProgressionV1TalentNodeCostBi",
    "ProgressionV1TalentPreset",
    "ProgressionV1TalentProgress",
    "ProgressionV1TalentTree",
    "ProgressionV1UpdatePresetRequest",
    "ProgressionV1UpdateTreeRequest",
    "ReferralV1GetMyReferralCodeResponse",
    "ReferralV1GetMyReferralStatsResponse",
    "ReferralV1GetMyReferralStatsResponseTotalCoinsEarned",
    "ReferralV1GetMyReferralStatsResponseTotalReferrals",
    "RulesV1CreateQuestionResponse",
    "RulesV1DeleteQuestionRequest",
    "RulesV1DeleteQuestionResponse",
    "RulesV1GetRandomQuestionsRequest",
    "RulesV1GetRandomQuestionsResponse",
    "RulesV1GetRandomQuestionsResponseQuestion",
    "RulesV1ListQuestionsRequest",
    "RulesV1ListQuestionsResponse",
    "RulesV1ListQuestionsResponseQuestion",
    "ServerinfoV1TotalOnlineRequest",
    "ServerinfoV1TotalOnlineResponse",
    "ServerinfoV1WorldTimeRequest",
    "ServerinfoV1WorldTimeResponse",
    "SettlementV1AcceptInvitationRequest",
    "SettlementV1AcceptInvitationResponse",
    "SettlementV1AddImperialFavorRequest",
    "SettlementV1AddImperialFavorRequestAmount",
    "SettlementV1AddImperialFavorResponse",
    "SettlementV1AddOwnerRequest",
    "SettlementV1AddOwnerResponse",
    "SettlementV1AddTagToSettlementRequest",
    "SettlementV1AddTagToSettlementResponse",
    "SettlementV1AdminUpdateSettlementRequest",
    "SettlementV1AdminUpdateSettlementResponse",
    "SettlementV1ApproveJoinRequestRequest",
    "SettlementV1ApproveJoinRequestResponse",
    "SettlementV1ApproveRequest",
    "SettlementV1ApproveResponse",
    "SettlementV1AssignRoleRequest",
    "SettlementV1AssignRoleResponse",
    "SettlementV1Attachment",
    "SettlementV1CancelJoinRequestRequest",
    "SettlementV1CancelJoinRequestResponse",
    "SettlementV1CreateJoinRequestRequest",
    "SettlementV1CreateJoinRequestResponse",
    "SettlementV1CreateRoleRequest",
    "SettlementV1CreateRoleResponse",
    "SettlementV1DeductImperialFavorRequest",
    "SettlementV1DeductImperialFavorRequestAmount",
    "SettlementV1DeductImperialFavorResponse",
    "SettlementV1DeleteRoleRequest",
    "SettlementV1DeleteRoleResponse",
    "SettlementV1DeleteSettlementRequest",
    "SettlementV1DeleteSettlementResponse",
    "SettlementV1DeleteTagRequest",
    "SettlementV1GetByUserIdRequest",
    "SettlementV1GetByUserIdResponse",
    "SettlementV1GetInvitationsRequest",
    "SettlementV1GetInvitationsResponse",
    "SettlementV1GetMyJoinRequestsRequest",
    "SettlementV1GetMyJoinRequestsResponse",
    "SettlementV1GetRequest",
    "SettlementV1GetResponse",
    "SettlementV1GetTagRequest",
    "SettlementV1GetTagsByIdsResponse",
    "SettlementV1GetTagsRequest",
    "SettlementV1GetTagsResponse",
    "SettlementV1GetUserInvitationsRequest",
    "SettlementV1GetUserInvitationsResponse",
    "SettlementV1ImperialFavorLog",
    "SettlementV1ImperialFavorLogAmount",
    "SettlementV1ImperialFavorLogCreatedAt",
    "SettlementV1Invitation",
    "SettlementV1InviteMemberRequest",
    "SettlementV1InviteMemberResponse",
    "SettlementV1JoinRequest",
    "SettlementV1LeaveSettlementRequest",
    "SettlementV1LeaveSettlementResponse",
    "SettlementV1ListImperialFavorLogsRequest",
    "SettlementV1ListImperialFavorLogsResponse",
    "SettlementV1ListJoinRequestsRequest",
    "SettlementV1ListJoinRequestsResponse",
    "SettlementV1ListPendingRequest",
    "SettlementV1ListPendingResponse",
    "SettlementV1ListRequest",
    "SettlementV1ListResponse",
    "SettlementV1Member",
    "SettlementV1Permission",
    "SettlementV1RejectInvitationRequest",
    "SettlementV1RejectInvitationResponse",
    "SettlementV1RejectJoinRequestRequest",
    "SettlementV1RejectJoinRequestResponse",
    "SettlementV1RejectRequest",
    "SettlementV1RejectResponse",
    "SettlementV1RemoveMemberRequest",
    "SettlementV1RemoveMemberResponse",
    "SettlementV1RemoveOwnerRequest",
    "SettlementV1RemoveOwnerResponse",
    "SettlementV1RemoveTagFromSettlementRequest",
    "SettlementV1RemoveTagFromSettlementResponse",
    "SettlementV1RevokeInvitationRequest",
    "SettlementV1RevokeInvitationResponse",
    "SettlementV1Role",
    "SettlementV1SetRolesEnabledRequest",
    "SettlementV1SetRolesEnabledResponse",
    "SettlementV1Settlement",
    "SettlementV1SettlementCreatedAt",
    "SettlementV1SettlementImperialFavor",
    "SettlementV1SettlementTag",
    "SettlementV1SettlementType",
    "SettlementV1SettlementUpdatedAt",
    "SettlementV1SubmitRequestSubmitAttachment",
    "SettlementV1SubmitRequestType",
    "SettlementV1SubmitResponse",
    "SettlementV1TagReference",
    "SettlementV1TransferImperialFavorRequest",
    "SettlementV1TransferImperialFavorRequestAmount",
    "SettlementV1TransferImperialFavorResponse",
    "SettlementV1TransferOwnershipRequest",
    "SettlementV1TransferOwnershipResponse",
    "SettlementV1UnassignRoleRequest",
    "SettlementV1UnassignRoleResponse",
    "SettlementV1UpdateContactInfoRequest",
    "SettlementV1UpdateContactInfoResponse",
    "SettlementV1UpdateRoleRequest",
    "SettlementV1UpdateRoleResponse",
    "SettlementV1UpdateSettlementRequest",
    "SettlementV1UpdateSettlementRequestUpdateAttachment",
    "SettlementV1UpdateSettlementResponse",
    "SettlementV1UpdateTagRequest",
    "SettlementV1Vector2",
    "SettlementV1VerificationStatusRequest",
    "SettlementV1VerificationStatusResponse",
    "StatsServiceGetOnlineStatsRequestStartedAt",
    "StatsV1OnlineStatsRequest",
    "StatsV1OnlineStatsRequestStartedAt",
    "StatsV1OnlineStatsRequestStatsFilter",
    "StatsV1OnlineStatsResponse",
    "StatsV1PlayerStatsRequest",
    "StatsV1PlayerStatsResponse",
    "StatsV1PlayerStatsResponseLastOnline",
    "TrademarketV1CreateResponse",
    "UserV1BatchGetUsersRequest",
    "UserV1BatchGetUsersResponse",
    "UserV1ChangeNicknameRequest",
    "UserV1ChangeNicknameResponse",
    "UserV1GetUserRequest",
    "UserV1SearchUsersRequest",
    "UserV1SearchUsersResponse",
    "UserV1UpdateAvatarRequest",
    "UserV1User",
    "UserV1UserImage",
    "VerificationV1Answer",
    "VerificationV1ApproveRequest",
    "VerificationV1ApproveResponse",
    "VerificationV1DetailsRequest",
    "VerificationV1DetailsResponse",
    "VerificationV1ListRequest",
    "VerificationV1ListResponse",
    "VerificationV1ListResponseVerifyUserRequest",
    "VerificationV1RejectRequest",
    "VerificationV1RejectRequestRejectReason",
    "VerificationV1RejectResponse",
    "VerificationV1SubmitResponse",
    "VerificationV1VerifyStatusByNameRequest",
    "VerificationV1VerifyStatusRequest",
    "VerificationV1VerifyStatusResponse",
]
