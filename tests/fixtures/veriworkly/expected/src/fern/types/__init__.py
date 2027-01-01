



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .affiliate_click_response import AffiliateClickResponse
    from .affiliate_click_response_data import AffiliateClickResponseData
    from .affiliate_dashboard import AffiliateDashboard
    from .affiliate_dashboard_affiliate_status import AffiliateDashboardAffiliateStatus
    from .affiliate_dashboard_affiliate_tier import AffiliateDashboardAffiliateTier
    from .affiliate_dashboard_referrals_item import AffiliateDashboardReferralsItem
    from .affiliate_dashboard_referrals_item_status import AffiliateDashboardReferralsItemStatus
    from .affiliate_dashboard_response import AffiliateDashboardResponse
    from .affiliate_dashboard_tier_progress import AffiliateDashboardTierProgress
    from .affiliate_dashboard_tiers_item import AffiliateDashboardTiersItem
    from .affiliate_dashboard_wallet import AffiliateDashboardWallet
    from .affiliate_leaderboard_entry import AffiliateLeaderboardEntry
    from .affiliate_leaderboard_entry_user import AffiliateLeaderboardEntryUser
    from .affiliate_leaderboard_entry_user_affiliate_tier import AffiliateLeaderboardEntryUserAffiliateTier
    from .affiliate_leaderboard_response import AffiliateLeaderboardResponse
    from .affiliate_referral_response import AffiliateReferralResponse
    from .affiliate_withdrawal_response import AffiliateWithdrawalResponse
    from .ai_action_cost import AiActionCost
    from .ai_action_cost_costs import AiActionCostCosts
    from .ai_action_key import AiActionKey
    from .ai_actions_response import AiActionsResponse
    from .ai_generate_response import AiGenerateResponse
    from .ai_generate_response_data import AiGenerateResponseData
    from .ai_generate_response_data_credits import AiGenerateResponseDataCredits
    from .ai_generate_response_data_usage import AiGenerateResponseDataUsage
    from .ambassador_application_response import AmbassadorApplicationResponse
    from .ambassador_application_response_data import AmbassadorApplicationResponseData
    from .ambassador_application_response_data_ambassador_status import (
        AmbassadorApplicationResponseDataAmbassadorStatus,
    )
    from .ambassador_status import AmbassadorStatus
    from .ambassador_status_ambassador_status import AmbassadorStatusAmbassadorStatus
    from .ambassador_status_response import AmbassadorStatusResponse
    from .api_key_create_response import ApiKeyCreateResponse
    from .api_key_detail import ApiKeyDetail
    from .api_key_detail_response import ApiKeyDetailResponse
    from .api_key_list_item import ApiKeyListItem
    from .api_key_list_response import ApiKeyListResponse
    from .api_key_list_response_data import ApiKeyListResponseData
    from .api_key_scope import ApiKeyScope
    from .api_key_secret import ApiKeySecret
    from .ats_ai_insights import AtsAiInsights
    from .ats_analyze_response import AtsAnalyzeResponse
    from .ats_analyze_response_data import AtsAnalyzeResponseData
    from .ats_analyze_response_data_ai_status import AtsAnalyzeResponseDataAiStatus
    from .ats_category_score import AtsCategoryScore
    from .ats_check_response import AtsCheckResponse
    from .ats_check_response_data import AtsCheckResponseData
    from .ats_convert_resume_response import AtsConvertResumeResponse
    from .ats_convert_resume_response_data import AtsConvertResumeResponseData
    from .ats_converted_resume import AtsConvertedResume
    from .ats_converted_resume_basics import AtsConvertedResumeBasics
    from .ats_converted_resume_links_item import AtsConvertedResumeLinksItem
    from .ats_extract_response import AtsExtractResponse
    from .ats_extract_response_data import AtsExtractResponseData
    from .ats_full_report import AtsFullReport
    from .ats_full_report_verdict import AtsFullReportVerdict
    from .ats_full_report_version import AtsFullReportVersion
    from .ats_layout_signals import AtsLayoutSignals
    from .ats_parsed_date import AtsParsedDate
    from .ats_parsed_resume import AtsParsedResume
    from .ats_parsed_resume_education_item import AtsParsedResumeEducationItem
    from .ats_parsed_resume_education_item_level import AtsParsedResumeEducationItemLevel
    from .ats_parsed_resume_highest_degree import AtsParsedResumeHighestDegree
    from .ats_parsed_resume_roles_item import AtsParsedResumeRolesItem
    from .ats_quota_response import AtsQuotaResponse
    from .ats_quota_summary import AtsQuotaSummary
    from .ats_quota_summary_extract import AtsQuotaSummaryExtract
    from .ats_quota_summary_pricing import AtsQuotaSummaryPricing
    from .ats_quota_summary_pricing_analysis_credits import AtsQuotaSummaryPricingAnalysisCredits
    from .ats_quota_summary_pricing_job_url_analysis_credits import AtsQuotaSummaryPricingJobUrlAnalysisCredits
    from .ats_quota_summary_tier import AtsQuotaSummaryTier
    from .ats_report import AtsReport
    from .ats_restricted_report import AtsRestrictedReport
    from .ats_restricted_report_verdict import AtsRestrictedReportVerdict
    from .ats_restricted_report_version import AtsRestrictedReportVersion
    from .ats_rule_result import AtsRuleResult
    from .ats_rule_result_severity import AtsRuleResultSeverity
    from .billing_history_event import BillingHistoryEvent
    from .billing_history_response import BillingHistoryResponse
    from .billing_portal_response import BillingPortalResponse
    from .billing_portal_response_data import BillingPortalResponseData
    from .billing_summary import BillingSummary
    from .billing_summary_add_ons_item import BillingSummaryAddOnsItem
    from .billing_summary_interval import BillingSummaryInterval
    from .billing_summary_plan import BillingSummaryPlan
    from .billing_summary_product_key import BillingSummaryProductKey
    from .billing_summary_publication_status import BillingSummaryPublicationStatus
    from .billing_summary_response import BillingSummaryResponse
    from .cancel_checkout_response import CancelCheckoutResponse
    from .cancel_checkout_response_data import CancelCheckoutResponseData
    from .changelog_entry import ChangelogEntry
    from .changelog_entry_response import ChangelogEntryResponse
    from .changelog_entry_type import ChangelogEntryType
    from .changelog_list_data import ChangelogListData
    from .changelog_list_response import ChangelogListResponse
    from .changelog_pr_ref import ChangelogPrRef
    from .changelog_pr_ref_author import ChangelogPrRefAuthor
    from .changelog_stats import ChangelogStats
    from .changelog_stats_latest import ChangelogStatsLatest
    from .changelog_stats_response import ChangelogStatsResponse
    from .changelog_stats_top_contributors_item import ChangelogStatsTopContributorsItem
    from .checkout_response import CheckoutResponse
    from .checkout_response_data import CheckoutResponseData
    from .credit_history_entry import CreditHistoryEntry
    from .credit_history_response import CreditHistoryResponse
    from .credit_pack_checkout_response import CreditPackCheckoutResponse
    from .credit_pack_checkout_response_data import CreditPackCheckoutResponseData
    from .credit_wallet import CreditWallet
    from .credit_wallet_response import CreditWalletResponse
    from .document import Document
    from .document_list_response import DocumentListResponse
    from .document_response import DocumentResponse
    from .document_type import DocumentType
    from .document_visibility import DocumentVisibility
    from .error_response import ErrorResponse
    from .error_response_details_item import ErrorResponseDetailsItem
    from .generic_success_response import GenericSuccessResponse
    from .git_hub_issues_data import GitHubIssuesData
    from .git_hub_issues_response import GitHubIssuesResponse
    from .git_hub_item import GitHubItem
    from .git_hub_item_kind import GitHubItemKind
    from .git_hub_item_status import GitHubItemStatus
    from .git_hub_stats import GitHubStats
    from .git_hub_stats_data import GitHubStatsData
    from .git_hub_stats_response import GitHubStatsResponse
    from .health_liveness_data import HealthLivenessData
    from .health_liveness_data_status import HealthLivenessDataStatus
    from .health_liveness_response import HealthLivenessResponse
    from .health_ready_data import HealthReadyData
    from .health_ready_data_database import HealthReadyDataDatabase
    from .health_ready_data_redis import HealthReadyDataRedis
    from .health_ready_data_status import HealthReadyDataStatus
    from .health_ready_response import HealthReadyResponse
    from .master_profile import MasterProfile
    from .master_profile_achievement_item import MasterProfileAchievementItem
    from .master_profile_additional_item import MasterProfileAdditionalItem
    from .master_profile_award_item import MasterProfileAwardItem
    from .master_profile_basics import MasterProfileBasics
    from .master_profile_certificate_item import MasterProfileCertificateItem
    from .master_profile_content import MasterProfileContent
    from .master_profile_content_links import MasterProfileContentLinks
    from .master_profile_content_links_display_mode import MasterProfileContentLinksDisplayMode
    from .master_profile_custom_section import MasterProfileCustomSection
    from .master_profile_custom_section_kind import MasterProfileCustomSectionKind
    from .master_profile_customization import MasterProfileCustomization
    from .master_profile_education_item import MasterProfileEducationItem
    from .master_profile_experience_item import MasterProfileExperienceItem
    from .master_profile_interest_item import MasterProfileInterestItem
    from .master_profile_language_item import MasterProfileLanguageItem
    from .master_profile_language_item_fluency import MasterProfileLanguageItemFluency
    from .master_profile_link import MasterProfileLink
    from .master_profile_link_type import MasterProfileLinkType
    from .master_profile_project_item import MasterProfileProjectItem
    from .master_profile_publication_item import MasterProfilePublicationItem
    from .master_profile_reference_item import MasterProfileReferenceItem
    from .master_profile_response import MasterProfileResponse
    from .master_profile_response_data import MasterProfileResponseData
    from .master_profile_section_item import MasterProfileSectionItem
    from .master_profile_section_item_id import MasterProfileSectionItemId
    from .master_profile_skill_item import MasterProfileSkillItem
    from .master_profile_update_response import MasterProfileUpdateResponse
    from .master_profile_volunteer_item import MasterProfileVolunteerItem
    from .null_data_response import NullDataResponse
    from .offset_pagination_meta import OffsetPaginationMeta
    from .offset_pagination_meta_pagination import OffsetPaginationMetaPagination
    from .offset_pagination_meta_pagination_mode import OffsetPaginationMetaPaginationMode
    from .portfolio_analytics import PortfolioAnalytics
    from .portfolio_analytics_daily_item import PortfolioAnalyticsDailyItem
    from .portfolio_analytics_referrers_item import PortfolioAnalyticsReferrersItem
    from .portfolio_analytics_response import PortfolioAnalyticsResponse
    from .portfolio_asset_complete_response import PortfolioAssetCompleteResponse
    from .portfolio_asset_complete_response_data import PortfolioAssetCompleteResponseData
    from .portfolio_asset_upload_response import PortfolioAssetUploadResponse
    from .portfolio_asset_upload_response_data import PortfolioAssetUploadResponseData
    from .portfolio_draft import PortfolioDraft
    from .portfolio_draft_response import PortfolioDraftResponse
    from .portfolio_draft_template_id import PortfolioDraftTemplateId
    from .portfolio_me import PortfolioMe
    from .portfolio_me_publication import PortfolioMePublication
    from .portfolio_me_publication_status import PortfolioMePublicationStatus
    from .portfolio_me_response import PortfolioMeResponse
    from .portfolio_preview import PortfolioPreview
    from .portfolio_preview_response import PortfolioPreviewResponse
    from .portfolio_preview_template_id import PortfolioPreviewTemplateId
    from .portfolio_public_list_response import PortfolioPublicListResponse
    from .portfolio_public_response import PortfolioPublicResponse
    from .portfolio_public_summary import PortfolioPublicSummary
    from .portfolio_publication import PortfolioPublication
    from .portfolio_publication_record import PortfolioPublicationRecord
    from .portfolio_publication_record_status import PortfolioPublicationRecordStatus
    from .portfolio_publication_record_template_id import PortfolioPublicationRecordTemplateId
    from .portfolio_publication_status import PortfolioPublicationStatus
    from .portfolio_publication_template_id import PortfolioPublicationTemplateId
    from .portfolio_publish_response import PortfolioPublishResponse
    from .portfolio_publish_response_data import PortfolioPublishResponseData
    from .portfolio_subdomain_availability_response import PortfolioSubdomainAvailabilityResponse
    from .portfolio_subdomain_availability_response_data import PortfolioSubdomainAvailabilityResponseData
    from .portfolio_unpublish_response import PortfolioUnpublishResponse
    from .profile_import_quota import ProfileImportQuota
    from .profile_import_quota_response import ProfileImportQuotaResponse
    from .profile_import_quota_response_data import ProfileImportQuotaResponseData
    from .profile_import_response import ProfileImportResponse
    from .public_share_payload import PublicSharePayload
    from .public_share_response import PublicShareResponse
    from .roadmap_feature import RoadmapFeature
    from .roadmap_feature_detail import RoadmapFeatureDetail
    from .roadmap_feature_detail_interactions_item import RoadmapFeatureDetailInteractionsItem
    from .roadmap_feature_detail_interactions_item_user import RoadmapFeatureDetailInteractionsItemUser
    from .roadmap_feature_response import RoadmapFeatureResponse
    from .roadmap_feature_status import RoadmapFeatureStatus
    from .roadmap_list_data import RoadmapListData
    from .roadmap_list_response import RoadmapListResponse
    from .roadmap_stats import RoadmapStats
    from .roadmap_stats_response import RoadmapStatsResponse
    from .share_link import ShareLink
    from .share_link_list_response import ShareLinkListResponse
    from .share_link_list_response_data import ShareLinkListResponseData
    from .share_link_response import ShareLinkResponse
    from .shared_document_ids_response import SharedDocumentIdsResponse
    from .shared_document_ids_response_data import SharedDocumentIdsResponseData
    from .user_object import UserObject
    from .user_object_count import UserObjectCount
    from .user_response import UserResponse
    from .user_summary import UserSummary
    from .username_availability import UsernameAvailability
    from .username_availability_reason import UsernameAvailabilityReason
    from .username_availability_response import UsernameAvailabilityResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AffiliateClickResponse": ".affiliate_click_response",
    "AffiliateClickResponseData": ".affiliate_click_response_data",
    "AffiliateDashboard": ".affiliate_dashboard",
    "AffiliateDashboardAffiliateStatus": ".affiliate_dashboard_affiliate_status",
    "AffiliateDashboardAffiliateTier": ".affiliate_dashboard_affiliate_tier",
    "AffiliateDashboardReferralsItem": ".affiliate_dashboard_referrals_item",
    "AffiliateDashboardReferralsItemStatus": ".affiliate_dashboard_referrals_item_status",
    "AffiliateDashboardResponse": ".affiliate_dashboard_response",
    "AffiliateDashboardTierProgress": ".affiliate_dashboard_tier_progress",
    "AffiliateDashboardTiersItem": ".affiliate_dashboard_tiers_item",
    "AffiliateDashboardWallet": ".affiliate_dashboard_wallet",
    "AffiliateLeaderboardEntry": ".affiliate_leaderboard_entry",
    "AffiliateLeaderboardEntryUser": ".affiliate_leaderboard_entry_user",
    "AffiliateLeaderboardEntryUserAffiliateTier": ".affiliate_leaderboard_entry_user_affiliate_tier",
    "AffiliateLeaderboardResponse": ".affiliate_leaderboard_response",
    "AffiliateReferralResponse": ".affiliate_referral_response",
    "AffiliateWithdrawalResponse": ".affiliate_withdrawal_response",
    "AiActionCost": ".ai_action_cost",
    "AiActionCostCosts": ".ai_action_cost_costs",
    "AiActionKey": ".ai_action_key",
    "AiActionsResponse": ".ai_actions_response",
    "AiGenerateResponse": ".ai_generate_response",
    "AiGenerateResponseData": ".ai_generate_response_data",
    "AiGenerateResponseDataCredits": ".ai_generate_response_data_credits",
    "AiGenerateResponseDataUsage": ".ai_generate_response_data_usage",
    "AmbassadorApplicationResponse": ".ambassador_application_response",
    "AmbassadorApplicationResponseData": ".ambassador_application_response_data",
    "AmbassadorApplicationResponseDataAmbassadorStatus": ".ambassador_application_response_data_ambassador_status",
    "AmbassadorStatus": ".ambassador_status",
    "AmbassadorStatusAmbassadorStatus": ".ambassador_status_ambassador_status",
    "AmbassadorStatusResponse": ".ambassador_status_response",
    "ApiKeyCreateResponse": ".api_key_create_response",
    "ApiKeyDetail": ".api_key_detail",
    "ApiKeyDetailResponse": ".api_key_detail_response",
    "ApiKeyListItem": ".api_key_list_item",
    "ApiKeyListResponse": ".api_key_list_response",
    "ApiKeyListResponseData": ".api_key_list_response_data",
    "ApiKeyScope": ".api_key_scope",
    "ApiKeySecret": ".api_key_secret",
    "AtsAiInsights": ".ats_ai_insights",
    "AtsAnalyzeResponse": ".ats_analyze_response",
    "AtsAnalyzeResponseData": ".ats_analyze_response_data",
    "AtsAnalyzeResponseDataAiStatus": ".ats_analyze_response_data_ai_status",
    "AtsCategoryScore": ".ats_category_score",
    "AtsCheckResponse": ".ats_check_response",
    "AtsCheckResponseData": ".ats_check_response_data",
    "AtsConvertResumeResponse": ".ats_convert_resume_response",
    "AtsConvertResumeResponseData": ".ats_convert_resume_response_data",
    "AtsConvertedResume": ".ats_converted_resume",
    "AtsConvertedResumeBasics": ".ats_converted_resume_basics",
    "AtsConvertedResumeLinksItem": ".ats_converted_resume_links_item",
    "AtsExtractResponse": ".ats_extract_response",
    "AtsExtractResponseData": ".ats_extract_response_data",
    "AtsFullReport": ".ats_full_report",
    "AtsFullReportVerdict": ".ats_full_report_verdict",
    "AtsFullReportVersion": ".ats_full_report_version",
    "AtsLayoutSignals": ".ats_layout_signals",
    "AtsParsedDate": ".ats_parsed_date",
    "AtsParsedResume": ".ats_parsed_resume",
    "AtsParsedResumeEducationItem": ".ats_parsed_resume_education_item",
    "AtsParsedResumeEducationItemLevel": ".ats_parsed_resume_education_item_level",
    "AtsParsedResumeHighestDegree": ".ats_parsed_resume_highest_degree",
    "AtsParsedResumeRolesItem": ".ats_parsed_resume_roles_item",
    "AtsQuotaResponse": ".ats_quota_response",
    "AtsQuotaSummary": ".ats_quota_summary",
    "AtsQuotaSummaryExtract": ".ats_quota_summary_extract",
    "AtsQuotaSummaryPricing": ".ats_quota_summary_pricing",
    "AtsQuotaSummaryPricingAnalysisCredits": ".ats_quota_summary_pricing_analysis_credits",
    "AtsQuotaSummaryPricingJobUrlAnalysisCredits": ".ats_quota_summary_pricing_job_url_analysis_credits",
    "AtsQuotaSummaryTier": ".ats_quota_summary_tier",
    "AtsReport": ".ats_report",
    "AtsRestrictedReport": ".ats_restricted_report",
    "AtsRestrictedReportVerdict": ".ats_restricted_report_verdict",
    "AtsRestrictedReportVersion": ".ats_restricted_report_version",
    "AtsRuleResult": ".ats_rule_result",
    "AtsRuleResultSeverity": ".ats_rule_result_severity",
    "BillingHistoryEvent": ".billing_history_event",
    "BillingHistoryResponse": ".billing_history_response",
    "BillingPortalResponse": ".billing_portal_response",
    "BillingPortalResponseData": ".billing_portal_response_data",
    "BillingSummary": ".billing_summary",
    "BillingSummaryAddOnsItem": ".billing_summary_add_ons_item",
    "BillingSummaryInterval": ".billing_summary_interval",
    "BillingSummaryPlan": ".billing_summary_plan",
    "BillingSummaryProductKey": ".billing_summary_product_key",
    "BillingSummaryPublicationStatus": ".billing_summary_publication_status",
    "BillingSummaryResponse": ".billing_summary_response",
    "CancelCheckoutResponse": ".cancel_checkout_response",
    "CancelCheckoutResponseData": ".cancel_checkout_response_data",
    "ChangelogEntry": ".changelog_entry",
    "ChangelogEntryResponse": ".changelog_entry_response",
    "ChangelogEntryType": ".changelog_entry_type",
    "ChangelogListData": ".changelog_list_data",
    "ChangelogListResponse": ".changelog_list_response",
    "ChangelogPrRef": ".changelog_pr_ref",
    "ChangelogPrRefAuthor": ".changelog_pr_ref_author",
    "ChangelogStats": ".changelog_stats",
    "ChangelogStatsLatest": ".changelog_stats_latest",
    "ChangelogStatsResponse": ".changelog_stats_response",
    "ChangelogStatsTopContributorsItem": ".changelog_stats_top_contributors_item",
    "CheckoutResponse": ".checkout_response",
    "CheckoutResponseData": ".checkout_response_data",
    "CreditHistoryEntry": ".credit_history_entry",
    "CreditHistoryResponse": ".credit_history_response",
    "CreditPackCheckoutResponse": ".credit_pack_checkout_response",
    "CreditPackCheckoutResponseData": ".credit_pack_checkout_response_data",
    "CreditWallet": ".credit_wallet",
    "CreditWalletResponse": ".credit_wallet_response",
    "Document": ".document",
    "DocumentListResponse": ".document_list_response",
    "DocumentResponse": ".document_response",
    "DocumentType": ".document_type",
    "DocumentVisibility": ".document_visibility",
    "ErrorResponse": ".error_response",
    "ErrorResponseDetailsItem": ".error_response_details_item",
    "GenericSuccessResponse": ".generic_success_response",
    "GitHubIssuesData": ".git_hub_issues_data",
    "GitHubIssuesResponse": ".git_hub_issues_response",
    "GitHubItem": ".git_hub_item",
    "GitHubItemKind": ".git_hub_item_kind",
    "GitHubItemStatus": ".git_hub_item_status",
    "GitHubStats": ".git_hub_stats",
    "GitHubStatsData": ".git_hub_stats_data",
    "GitHubStatsResponse": ".git_hub_stats_response",
    "HealthLivenessData": ".health_liveness_data",
    "HealthLivenessDataStatus": ".health_liveness_data_status",
    "HealthLivenessResponse": ".health_liveness_response",
    "HealthReadyData": ".health_ready_data",
    "HealthReadyDataDatabase": ".health_ready_data_database",
    "HealthReadyDataRedis": ".health_ready_data_redis",
    "HealthReadyDataStatus": ".health_ready_data_status",
    "HealthReadyResponse": ".health_ready_response",
    "MasterProfile": ".master_profile",
    "MasterProfileAchievementItem": ".master_profile_achievement_item",
    "MasterProfileAdditionalItem": ".master_profile_additional_item",
    "MasterProfileAwardItem": ".master_profile_award_item",
    "MasterProfileBasics": ".master_profile_basics",
    "MasterProfileCertificateItem": ".master_profile_certificate_item",
    "MasterProfileContent": ".master_profile_content",
    "MasterProfileContentLinks": ".master_profile_content_links",
    "MasterProfileContentLinksDisplayMode": ".master_profile_content_links_display_mode",
    "MasterProfileCustomSection": ".master_profile_custom_section",
    "MasterProfileCustomSectionKind": ".master_profile_custom_section_kind",
    "MasterProfileCustomization": ".master_profile_customization",
    "MasterProfileEducationItem": ".master_profile_education_item",
    "MasterProfileExperienceItem": ".master_profile_experience_item",
    "MasterProfileInterestItem": ".master_profile_interest_item",
    "MasterProfileLanguageItem": ".master_profile_language_item",
    "MasterProfileLanguageItemFluency": ".master_profile_language_item_fluency",
    "MasterProfileLink": ".master_profile_link",
    "MasterProfileLinkType": ".master_profile_link_type",
    "MasterProfileProjectItem": ".master_profile_project_item",
    "MasterProfilePublicationItem": ".master_profile_publication_item",
    "MasterProfileReferenceItem": ".master_profile_reference_item",
    "MasterProfileResponse": ".master_profile_response",
    "MasterProfileResponseData": ".master_profile_response_data",
    "MasterProfileSectionItem": ".master_profile_section_item",
    "MasterProfileSectionItemId": ".master_profile_section_item_id",
    "MasterProfileSkillItem": ".master_profile_skill_item",
    "MasterProfileUpdateResponse": ".master_profile_update_response",
    "MasterProfileVolunteerItem": ".master_profile_volunteer_item",
    "NullDataResponse": ".null_data_response",
    "OffsetPaginationMeta": ".offset_pagination_meta",
    "OffsetPaginationMetaPagination": ".offset_pagination_meta_pagination",
    "OffsetPaginationMetaPaginationMode": ".offset_pagination_meta_pagination_mode",
    "PortfolioAnalytics": ".portfolio_analytics",
    "PortfolioAnalyticsDailyItem": ".portfolio_analytics_daily_item",
    "PortfolioAnalyticsReferrersItem": ".portfolio_analytics_referrers_item",
    "PortfolioAnalyticsResponse": ".portfolio_analytics_response",
    "PortfolioAssetCompleteResponse": ".portfolio_asset_complete_response",
    "PortfolioAssetCompleteResponseData": ".portfolio_asset_complete_response_data",
    "PortfolioAssetUploadResponse": ".portfolio_asset_upload_response",
    "PortfolioAssetUploadResponseData": ".portfolio_asset_upload_response_data",
    "PortfolioDraft": ".portfolio_draft",
    "PortfolioDraftResponse": ".portfolio_draft_response",
    "PortfolioDraftTemplateId": ".portfolio_draft_template_id",
    "PortfolioMe": ".portfolio_me",
    "PortfolioMePublication": ".portfolio_me_publication",
    "PortfolioMePublicationStatus": ".portfolio_me_publication_status",
    "PortfolioMeResponse": ".portfolio_me_response",
    "PortfolioPreview": ".portfolio_preview",
    "PortfolioPreviewResponse": ".portfolio_preview_response",
    "PortfolioPreviewTemplateId": ".portfolio_preview_template_id",
    "PortfolioPublicListResponse": ".portfolio_public_list_response",
    "PortfolioPublicResponse": ".portfolio_public_response",
    "PortfolioPublicSummary": ".portfolio_public_summary",
    "PortfolioPublication": ".portfolio_publication",
    "PortfolioPublicationRecord": ".portfolio_publication_record",
    "PortfolioPublicationRecordStatus": ".portfolio_publication_record_status",
    "PortfolioPublicationRecordTemplateId": ".portfolio_publication_record_template_id",
    "PortfolioPublicationStatus": ".portfolio_publication_status",
    "PortfolioPublicationTemplateId": ".portfolio_publication_template_id",
    "PortfolioPublishResponse": ".portfolio_publish_response",
    "PortfolioPublishResponseData": ".portfolio_publish_response_data",
    "PortfolioSubdomainAvailabilityResponse": ".portfolio_subdomain_availability_response",
    "PortfolioSubdomainAvailabilityResponseData": ".portfolio_subdomain_availability_response_data",
    "PortfolioUnpublishResponse": ".portfolio_unpublish_response",
    "ProfileImportQuota": ".profile_import_quota",
    "ProfileImportQuotaResponse": ".profile_import_quota_response",
    "ProfileImportQuotaResponseData": ".profile_import_quota_response_data",
    "ProfileImportResponse": ".profile_import_response",
    "PublicSharePayload": ".public_share_payload",
    "PublicShareResponse": ".public_share_response",
    "RoadmapFeature": ".roadmap_feature",
    "RoadmapFeatureDetail": ".roadmap_feature_detail",
    "RoadmapFeatureDetailInteractionsItem": ".roadmap_feature_detail_interactions_item",
    "RoadmapFeatureDetailInteractionsItemUser": ".roadmap_feature_detail_interactions_item_user",
    "RoadmapFeatureResponse": ".roadmap_feature_response",
    "RoadmapFeatureStatus": ".roadmap_feature_status",
    "RoadmapListData": ".roadmap_list_data",
    "RoadmapListResponse": ".roadmap_list_response",
    "RoadmapStats": ".roadmap_stats",
    "RoadmapStatsResponse": ".roadmap_stats_response",
    "ShareLink": ".share_link",
    "ShareLinkListResponse": ".share_link_list_response",
    "ShareLinkListResponseData": ".share_link_list_response_data",
    "ShareLinkResponse": ".share_link_response",
    "SharedDocumentIdsResponse": ".shared_document_ids_response",
    "SharedDocumentIdsResponseData": ".shared_document_ids_response_data",
    "UserObject": ".user_object",
    "UserObjectCount": ".user_object_count",
    "UserResponse": ".user_response",
    "UserSummary": ".user_summary",
    "UsernameAvailability": ".username_availability",
    "UsernameAvailabilityReason": ".username_availability_reason",
    "UsernameAvailabilityResponse": ".username_availability_response",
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
    "AffiliateClickResponse",
    "AffiliateClickResponseData",
    "AffiliateDashboard",
    "AffiliateDashboardAffiliateStatus",
    "AffiliateDashboardAffiliateTier",
    "AffiliateDashboardReferralsItem",
    "AffiliateDashboardReferralsItemStatus",
    "AffiliateDashboardResponse",
    "AffiliateDashboardTierProgress",
    "AffiliateDashboardTiersItem",
    "AffiliateDashboardWallet",
    "AffiliateLeaderboardEntry",
    "AffiliateLeaderboardEntryUser",
    "AffiliateLeaderboardEntryUserAffiliateTier",
    "AffiliateLeaderboardResponse",
    "AffiliateReferralResponse",
    "AffiliateWithdrawalResponse",
    "AiActionCost",
    "AiActionCostCosts",
    "AiActionKey",
    "AiActionsResponse",
    "AiGenerateResponse",
    "AiGenerateResponseData",
    "AiGenerateResponseDataCredits",
    "AiGenerateResponseDataUsage",
    "AmbassadorApplicationResponse",
    "AmbassadorApplicationResponseData",
    "AmbassadorApplicationResponseDataAmbassadorStatus",
    "AmbassadorStatus",
    "AmbassadorStatusAmbassadorStatus",
    "AmbassadorStatusResponse",
    "ApiKeyCreateResponse",
    "ApiKeyDetail",
    "ApiKeyDetailResponse",
    "ApiKeyListItem",
    "ApiKeyListResponse",
    "ApiKeyListResponseData",
    "ApiKeyScope",
    "ApiKeySecret",
    "AtsAiInsights",
    "AtsAnalyzeResponse",
    "AtsAnalyzeResponseData",
    "AtsAnalyzeResponseDataAiStatus",
    "AtsCategoryScore",
    "AtsCheckResponse",
    "AtsCheckResponseData",
    "AtsConvertResumeResponse",
    "AtsConvertResumeResponseData",
    "AtsConvertedResume",
    "AtsConvertedResumeBasics",
    "AtsConvertedResumeLinksItem",
    "AtsExtractResponse",
    "AtsExtractResponseData",
    "AtsFullReport",
    "AtsFullReportVerdict",
    "AtsFullReportVersion",
    "AtsLayoutSignals",
    "AtsParsedDate",
    "AtsParsedResume",
    "AtsParsedResumeEducationItem",
    "AtsParsedResumeEducationItemLevel",
    "AtsParsedResumeHighestDegree",
    "AtsParsedResumeRolesItem",
    "AtsQuotaResponse",
    "AtsQuotaSummary",
    "AtsQuotaSummaryExtract",
    "AtsQuotaSummaryPricing",
    "AtsQuotaSummaryPricingAnalysisCredits",
    "AtsQuotaSummaryPricingJobUrlAnalysisCredits",
    "AtsQuotaSummaryTier",
    "AtsReport",
    "AtsRestrictedReport",
    "AtsRestrictedReportVerdict",
    "AtsRestrictedReportVersion",
    "AtsRuleResult",
    "AtsRuleResultSeverity",
    "BillingHistoryEvent",
    "BillingHistoryResponse",
    "BillingPortalResponse",
    "BillingPortalResponseData",
    "BillingSummary",
    "BillingSummaryAddOnsItem",
    "BillingSummaryInterval",
    "BillingSummaryPlan",
    "BillingSummaryProductKey",
    "BillingSummaryPublicationStatus",
    "BillingSummaryResponse",
    "CancelCheckoutResponse",
    "CancelCheckoutResponseData",
    "ChangelogEntry",
    "ChangelogEntryResponse",
    "ChangelogEntryType",
    "ChangelogListData",
    "ChangelogListResponse",
    "ChangelogPrRef",
    "ChangelogPrRefAuthor",
    "ChangelogStats",
    "ChangelogStatsLatest",
    "ChangelogStatsResponse",
    "ChangelogStatsTopContributorsItem",
    "CheckoutResponse",
    "CheckoutResponseData",
    "CreditHistoryEntry",
    "CreditHistoryResponse",
    "CreditPackCheckoutResponse",
    "CreditPackCheckoutResponseData",
    "CreditWallet",
    "CreditWalletResponse",
    "Document",
    "DocumentListResponse",
    "DocumentResponse",
    "DocumentType",
    "DocumentVisibility",
    "ErrorResponse",
    "ErrorResponseDetailsItem",
    "GenericSuccessResponse",
    "GitHubIssuesData",
    "GitHubIssuesResponse",
    "GitHubItem",
    "GitHubItemKind",
    "GitHubItemStatus",
    "GitHubStats",
    "GitHubStatsData",
    "GitHubStatsResponse",
    "HealthLivenessData",
    "HealthLivenessDataStatus",
    "HealthLivenessResponse",
    "HealthReadyData",
    "HealthReadyDataDatabase",
    "HealthReadyDataRedis",
    "HealthReadyDataStatus",
    "HealthReadyResponse",
    "MasterProfile",
    "MasterProfileAchievementItem",
    "MasterProfileAdditionalItem",
    "MasterProfileAwardItem",
    "MasterProfileBasics",
    "MasterProfileCertificateItem",
    "MasterProfileContent",
    "MasterProfileContentLinks",
    "MasterProfileContentLinksDisplayMode",
    "MasterProfileCustomSection",
    "MasterProfileCustomSectionKind",
    "MasterProfileCustomization",
    "MasterProfileEducationItem",
    "MasterProfileExperienceItem",
    "MasterProfileInterestItem",
    "MasterProfileLanguageItem",
    "MasterProfileLanguageItemFluency",
    "MasterProfileLink",
    "MasterProfileLinkType",
    "MasterProfileProjectItem",
    "MasterProfilePublicationItem",
    "MasterProfileReferenceItem",
    "MasterProfileResponse",
    "MasterProfileResponseData",
    "MasterProfileSectionItem",
    "MasterProfileSectionItemId",
    "MasterProfileSkillItem",
    "MasterProfileUpdateResponse",
    "MasterProfileVolunteerItem",
    "NullDataResponse",
    "OffsetPaginationMeta",
    "OffsetPaginationMetaPagination",
    "OffsetPaginationMetaPaginationMode",
    "PortfolioAnalytics",
    "PortfolioAnalyticsDailyItem",
    "PortfolioAnalyticsReferrersItem",
    "PortfolioAnalyticsResponse",
    "PortfolioAssetCompleteResponse",
    "PortfolioAssetCompleteResponseData",
    "PortfolioAssetUploadResponse",
    "PortfolioAssetUploadResponseData",
    "PortfolioDraft",
    "PortfolioDraftResponse",
    "PortfolioDraftTemplateId",
    "PortfolioMe",
    "PortfolioMePublication",
    "PortfolioMePublicationStatus",
    "PortfolioMeResponse",
    "PortfolioPreview",
    "PortfolioPreviewResponse",
    "PortfolioPreviewTemplateId",
    "PortfolioPublicListResponse",
    "PortfolioPublicResponse",
    "PortfolioPublicSummary",
    "PortfolioPublication",
    "PortfolioPublicationRecord",
    "PortfolioPublicationRecordStatus",
    "PortfolioPublicationRecordTemplateId",
    "PortfolioPublicationStatus",
    "PortfolioPublicationTemplateId",
    "PortfolioPublishResponse",
    "PortfolioPublishResponseData",
    "PortfolioSubdomainAvailabilityResponse",
    "PortfolioSubdomainAvailabilityResponseData",
    "PortfolioUnpublishResponse",
    "ProfileImportQuota",
    "ProfileImportQuotaResponse",
    "ProfileImportQuotaResponseData",
    "ProfileImportResponse",
    "PublicSharePayload",
    "PublicShareResponse",
    "RoadmapFeature",
    "RoadmapFeatureDetail",
    "RoadmapFeatureDetailInteractionsItem",
    "RoadmapFeatureDetailInteractionsItemUser",
    "RoadmapFeatureResponse",
    "RoadmapFeatureStatus",
    "RoadmapListData",
    "RoadmapListResponse",
    "RoadmapStats",
    "RoadmapStatsResponse",
    "ShareLink",
    "ShareLinkListResponse",
    "ShareLinkListResponseData",
    "ShareLinkResponse",
    "SharedDocumentIdsResponse",
    "SharedDocumentIdsResponseData",
    "UserObject",
    "UserObjectCount",
    "UserResponse",
    "UserSummary",
    "UsernameAvailability",
    "UsernameAvailabilityReason",
    "UsernameAvailabilityResponse",
]
