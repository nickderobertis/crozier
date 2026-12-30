

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType(enum.StrEnum):
    AFFINITY_TYPE_UNKNOWN = "AFFINITY_TYPE_UNKNOWN"
    EMAIL_AUTOCOMPLETE = "EMAIL_AUTOCOMPLETE"
    CONTACTS_PLUS_FREQUENTLY_CONTACTED = "CONTACTS_PLUS_FREQUENTLY_CONTACTED"
    CHAT_AUTOCOMPLETE = "CHAT_AUTOCOMPLETE"
    GPLUS_AUTOCOMPLETE = "GPLUS_AUTOCOMPLETE"
    GLASS_AFFINITY = "GLASS_AFFINITY"
    PEOPLE_AUTOCOMPLETE_SOCIAL = "PEOPLE_AUTOCOMPLETE_SOCIAL"
    FIELD_AUTOCOMPLETE_SOCIAL = "FIELD_AUTOCOMPLETE_SOCIAL"
    CONTACTS_PLUS_EMAIL = "CONTACTS_PLUS_EMAIL"
    PHOTOS_PEOPLE_TO_SHARE_WITH_SUGGESTIONS = "PHOTOS_PEOPLE_TO_SHARE_WITH_SUGGESTIONS"
    PHOTOS_FIELDS_TO_SHARE_WITH_SUGGESTIONS = "PHOTOS_FIELDS_TO_SHARE_WITH_SUGGESTIONS"
    INBOX_AFFINITY = "INBOX_AFFINITY"
    DYNAMITE_AFFINITY = "DYNAMITE_AFFINITY"
    PHOTOS_SUGGESTIONS_AFFINITY = "PHOTOS_SUGGESTIONS_AFFINITY"
    PHOTOS_SUGGESTED_TARGETS = "PHOTOS_SUGGESTED_TARGETS"
    PHOTOS_ASSISTANT_SUGGESTIONS_AFFINITY = "PHOTOS_ASSISTANT_SUGGESTIONS_AFFINITY"
    DRIVE_AUTOCOMPLETE = "DRIVE_AUTOCOMPLETE"
    WALLET_PEOPLE_TO_PAY_SUGGESTIONS = "WALLET_PEOPLE_TO_PAY_SUGGESTIONS"
    CONTACTS_PLUS_CONTACT_CENTRIC = "CONTACTS_PLUS_CONTACT_CENTRIC"
    POMEROY_AFFINITY = "POMEROY_AFFINITY"
    CALENDAR_AFFINITY = "CALENDAR_AFFINITY"
    SPACES_APP_PEOPLE_AFFINITY = "SPACES_APP_PEOPLE_AFFINITY"
    HOMEROOM_AFFINITY = "HOMEROOM_AFFINITY"
    PEOPLE_PLAYGROUND_AFFINITY = "PEOPLE_PLAYGROUND_AFFINITY"
    FAMILY_AFFINITY = "FAMILY_AFFINITY"
    CONTACTS_ASSISTANT_SUGGESTED_CONTACTS = "CONTACTS_ASSISTANT_SUGGESTED_CONTACTS"
    TRIPS_AFFINITY = "TRIPS_AFFINITY"
    GOOGLE_VOICE_AFFINITY = "GOOGLE_VOICE_AFFINITY"
    PHOTOS_FACE_AFFINITY = "PHOTOS_FACE_AFFINITY"
    G3DOC_AUTOCOMPLETE = "G3DOC_AUTOCOMPLETE"
    LOUPE_SUGGESTIONS_AFFINITY = "LOUPE_SUGGESTIONS_AFFINITY"
    MAPS_SHARING_AFFINITY = "MAPS_SHARING_AFFINITY"
    CLOUD_SEARCH_AFFINITY = "CLOUD_SEARCH_AFFINITY"
    YOUTUBE_UNPLUGGED = "YOUTUBE_UNPLUGGED"
    JAM_AFFINITY = "JAM_AFFINITY"
    ITEM_SUGGEST_AFFINITY = "ITEM_SUGGEST_AFFINITY"
    ISSUE_TRACKER_AFFINITY = "ISSUE_TRACKER_AFFINITY"
    APPS_ASSISTANT_AFFINITY = "APPS_ASSISTANT_AFFINITY"
    APDL_CONTACT_CENTRIC_DEFAULT_AFFINITY = "APDL_CONTACT_CENTRIC_DEFAULT_AFFINITY"
    APDL_PROFILE_CENTRIC_DEFAULT_AFFINITY = "APDL_PROFILE_CENTRIC_DEFAULT_AFFINITY"
    SOCIAL_RECOVERY = "SOCIAL_RECOVERY"
    TEZ_AFFINITY = "TEZ_AFFINITY"
    NEWS_AFFINITY = "NEWS_AFFINITY"
    ALLO_AFFINITY = "ALLO_AFFINITY"
    GPLUS_PEOPLE_RECOMMENDATIONS = "GPLUS_PEOPLE_RECOMMENDATIONS"
    GPLUS_PEOPLE_RECOMMENDATIONS_SAME_DOMAIN = "GPLUS_PEOPLE_RECOMMENDATIONS_SAME_DOMAIN"
    DRIVE_AFFINITY = "DRIVE_AFFINITY"
    PODIUM_AFFINITY = "PODIUM_AFFINITY"
    ZOOM_SIGHTS_EMAIL_AFFINITY = "ZOOM_SIGHTS_EMAIL_AFFINITY"
    AIRDROME_AFFINITY = "AIRDROME_AFFINITY"
    HANGOUTS_MEET_AFFINITY = "HANGOUTS_MEET_AFFINITY"
    GALLERY_AFFINITY = "GALLERY_AFFINITY"
    AGSA_AFFINITY = "AGSA_AFFINITY"
    PAY_AFFINITY = "PAY_AFFINITY"
    SAVES_AFFINITY = "SAVES_AFFINITY"
    JASPER_AFFINITY = "JASPER_AFFINITY"
    GOOGLE_HOME_APP_AFFINITY = "GOOGLE_HOME_APP_AFFINITY"
    TOPAZ_TEAMS_AFFINITY = "TOPAZ_TEAMS_AFFINITY"
    DYNAMITE_OUT_OF_DOMAIN_AFFINITY = "DYNAMITE_OUT_OF_DOMAIN_AFFINITY"
    GOOGLE_VOICE_SIRI_EXTENSION_AFFINITY = "GOOGLE_VOICE_SIRI_EXTENSION_AFFINITY"
    COURSE_KIT_AFFINITY = "COURSE_KIT_AFFINITY"
    FORMS_AFFINITY = "FORMS_AFFINITY"
    NOVITAS_AFFINITY = "NOVITAS_AFFINITY"
    GTI_PEER_INTERACTIONS_AFFINITY = "GTI_PEER_INTERACTIONS_AFFINITY"
    ANDROID_EMERGENCY_AFFINITY = "ANDROID_EMERGENCY_AFFINITY"
    DATA_STUDIO_AFFINITY = "DATA_STUDIO_AFFINITY"
    SPUR_AFFINITY = "SPUR_AFFINITY"
    PLAY_GAMES_SERVICES_AFFINITY = "PLAY_GAMES_SERVICES_AFFINITY"
    GROUPS_ADD_MEMBER_AFFINITY = "GROUPS_ADD_MEMBER_AFFINITY"
    DUO_AFFINITY = "DUO_AFFINITY"
    MY_BUSINESS_AFFINITY = "MY_BUSINESS_AFFINITY"
    GMAIL_COMPOSE = "GMAIL_COMPOSE"
    NON_GPLUS_AFFINITY = "NON_GPLUS_AFFINITY"
    ABUSE_AFFINITY = "ABUSE_AFFINITY"
    ABUSE_AFFINITY_LITE = "ABUSE_AFFINITY_LITE"
    CALENDAR_PEEK_AFFINITY = "CALENDAR_PEEK_AFFINITY"
    HUB_CALL_AFFINITY = "HUB_CALL_AFFINITY"
    GSUITE_WORKFLOW_AFFINITY = "GSUITE_WORKFLOW_AFFINITY"
    VR_POLY_PRO_AFFINITY = "VR_POLY_PRO_AFFINITY"
    TASKS_AFFINITY = "TASKS_AFFINITY"
    GOOGLE_ONE_AFFINITY = "GOOGLE_ONE_AFFINITY"
    TRAVEL_AFFINITY = "TRAVEL_AFFINITY"
    GEO_DISCOVERY_FOLLOW_AFFINITY = "GEO_DISCOVERY_FOLLOW_AFFINITY"
    GMAIL_WEB_AFFINITY = "GMAIL_WEB_AFFINITY"
    ASSISTANT_SETTINGS_WEB_UI_AFFINITY = "ASSISTANT_SETTINGS_WEB_UI_AFFINITY"
    ARTIFEX_AFFINITY = "ARTIFEX_AFFINITY"
    CONTACT_STORE_DEFAULT_AFFINITY = "CONTACT_STORE_DEFAULT_AFFINITY"
    CONTACT_STORE_SELF_EXCLUSIVE = "CONTACT_STORE_SELF_EXCLUSIVE"
    PHOTOS_FACE_STALE_AFFINITY = "PHOTOS_FACE_STALE_AFFINITY"
    LANDSPEEDER_AFFINITY = "LANDSPEEDER_AFFINITY"
    GOOGLE_FI_AFFINITY = "GOOGLE_FI_AFFINITY"
    CONTACTS_PLUS_DOMAIN_ONLY = "CONTACTS_PLUS_DOMAIN_ONLY"
    PHOTOS_SUGGESTED_TARGETS_IN_APP_ONLY = "PHOTOS_SUGGESTED_TARGETS_IN_APP_ONLY"
    SOCIETY_AFFINITY = "SOCIETY_AFFINITY"
    NANDHI_TEST_SCHEDULER_AFFINITY = "NANDHI_TEST_SCHEDULER_AFFINITY"
    HIJACKING_HIGH_RISK_AFFINITY = "HIJACKING_HIGH_RISK_AFFINITY"
    TRUECOLOURS_AFFINITY = "TRUECOLOURS_AFFINITY"
    ESPRESSO_AFFINITY = "ESPRESSO_AFFINITY"
    TAG_AFFINITY = "TAG_AFFINITY"
    CORPBOT_AFFINITY = "CORPBOT_AFFINITY"
    SHOPPING_LIST_AFFINITY = "SHOPPING_LIST_AFFINITY"
    INTEGRATION_PLATFORM_AFFINITY = "INTEGRATION_PLATFORM_AFFINITY"
    HOT_ORDERS_UI_AFFINITY = "HOT_ORDERS_UI_AFFINITY"
    TELLY_MOBILE_APP_AFFINITY = "TELLY_MOBILE_APP_AFFINITY"
    NGA_SUGGESTION_RESOLUTION_AFFINITY = "NGA_SUGGESTION_RESOLUTION_AFFINITY"
    DUC_COMPANION_AFFINITY = "DUC_COMPANION_AFFINITY"
    TOG_AFFINITY = "TOG_AFFINITY"
    ANDROID_SYSTEM_INTELLIGENCE_AFFINITY = "ANDROID_SYSTEM_INTELLIGENCE_AFFINITY"
    EARTH_AFFINITY = "EARTH_AFFINITY"
    SHORTCUT_AFFINITY = "SHORTCUT_AFFINITY"
    CHROME_OS_SCALING_AFFINITY = "CHROME_OS_SCALING_AFFINITY"
    SHOWTIME_AFFINITY = "SHOWTIME_AFFINITY"
    PLAY_GAMES_SERVICES_EXPERIMENTAL = "PLAY_GAMES_SERVICES_EXPERIMENTAL"
    GUPPEEPS_AFFINITY = "GUPPEEPS_AFFINITY"
    NEST_AFFINITY = "NEST_AFFINITY"
    BLOGGER_AFFINITY = "BLOGGER_AFFINITY"
    INDIVIDUAL_OUTGOING_INTERACTIONS_RECENCY_RANK = "INDIVIDUAL_OUTGOING_INTERACTIONS_RECENCY_RANK"
    ASSISTANT_TOOLCHAIN_AFFINITY = "ASSISTANT_TOOLCHAIN_AFFINITY"
    CHAT_CONSERVER_FAVORITE_CONTACTS_AFFINITY = "CHAT_CONSERVER_FAVORITE_CONTACTS_AFFINITY"
    CHAT_CONSERVER_INVITEE_AFFINITY = "CHAT_CONSERVER_INVITEE_AFFINITY"
    GANTRY_AFFINITY = "GANTRY_AFFINITY"
    KINTARO_AFFINITY = "KINTARO_AFFINITY"
    KEEP_AFFINITY = "KEEP_AFFINITY"
    INCIDENTFLOW_AFFINITY = "INCIDENTFLOW_AFFINITY"
    DRIVE_MENTION_AFFINITY = "DRIVE_MENTION_AFFINITY"
    DRIVE_LOOKUP_AFFINITY = "DRIVE_LOOKUP_AFFINITY"
    PODCASTS_MANAGER_AFFINITY = "PODCASTS_MANAGER_AFFINITY"
    EMAIL_AUTOCOMPLETE_GG = "EMAIL_AUTOCOMPLETE_GG"
    ONE_REVIEWER_TOOL_AFFINITY = "ONE_REVIEWER_TOOL_AFFINITY"
    ASSISTANT_FAMILY_VERTICAL_AFFINITY = "ASSISTANT_FAMILY_VERTICAL_AFFINITY"
    STADIA_AFFINITY = "STADIA_AFFINITY"
    ATLAS_AFFINITY = "ATLAS_AFFINITY"
    CONSTELLATION_AFFINITY = "CONSTELLATION_AFFINITY"
    CORONADO_AFFINITY = "CORONADO_AFFINITY"
    WALLET_GOLDEN_GATE_AFFINITY = "WALLET_GOLDEN_GATE_AFFINITY"
    PUMICE_AFFINITY = "PUMICE_AFFINITY"
    DEMO_AFFINITY_DEFAULT_ALGO = "DEMO_AFFINITY_DEFAULT_ALGO"
    DEMO_AFFINITY_DEFAULT_ALGO_DOMAIN_ONLY = "DEMO_AFFINITY_DEFAULT_ALGO_DOMAIN_ONLY"
    DEMO_AFFINITY_EMAIL_ALGO = "DEMO_AFFINITY_EMAIL_ALGO"
    DEMO_AFFINITY_EMAIL_ALGO_DOMAIN_ONLY = "DEMO_AFFINITY_EMAIL_ALGO_DOMAIN_ONLY"
    BACKLIGHT_AFFINITY = "BACKLIGHT_AFFINITY"
    DYNAMITE_GROUPS_AFFINITY = "DYNAMITE_GROUPS_AFFINITY"
    DYNAMITE_OUT_OF_DOMAIN_GROUPS_AFFINITY = "DYNAMITE_OUT_OF_DOMAIN_GROUPS_AFFINITY"
    GLOSSARY_MANAGER_AFFINITY = "GLOSSARY_MANAGER_AFFINITY"
    ONEDEV_WORKFLOW_AFFINITY = "ONEDEV_WORKFLOW_AFFINITY"
    GSUITE_HUB_CALL_AFFINITY = "GSUITE_HUB_CALL_AFFINITY"
    AVALANCHE_AFFINITY = "AVALANCHE_AFFINITY"
    SANDTROUT_DEVICE_CONTACTS_AFFINITY = "SANDTROUT_DEVICE_CONTACTS_AFFINITY"
    DYNAMITE_ROOM_AFFINITY = "DYNAMITE_ROOM_AFFINITY"
    DESKBOOKING_AFFINITY = "DESKBOOKING_AFFINITY"
    TEZ_EXTENDED_AFFINITY = "TEZ_EXTENDED_AFFINITY"
    DRIVE_PROFILE_ONLY_AFFINITY = "DRIVE_PROFILE_ONLY_AFFINITY"
    OFFSEC_AFFINITY = "OFFSEC_AFFINITY"
    GOOGLE_HOME_FAMILY_AFFINITY = "GOOGLE_HOME_FAMILY_AFFINITY"
    ONEMARKET_CALENDAR_AFFINITY = "ONEMARKET_CALENDAR_AFFINITY"
    GPAY_MERCHANT_CONSOLE_AFFINITY = "GPAY_MERCHANT_CONSOLE_AFFINITY"
    WORDFLOW_AFFINITY = "WORDFLOW_AFFINITY"
    YOUTUBE_CREATOR_STUDIO_AFFINITY = "YOUTUBE_CREATOR_STUDIO_AFFINITY"
    BRICKS_AFFINITY = "BRICKS_AFFINITY"
    BUG_OBSERVER_AFFINITY = "BUG_OBSERVER_AFFINITY"
    ALPHASCHEDULE_AFFINITY = "ALPHASCHEDULE_AFFINITY"
    BURROW_AFFINITY = "BURROW_AFFINITY"
    TEAMSPACES_AFFINITY = "TEAMSPACES_AFFINITY"
    GMAIL_SMARTADDRESS_REPLACE_AFFINITY = "GMAIL_SMARTADDRESS_REPLACE_AFFINITY"
    GMAIL_SMARTADDRESS_EXPAND_AFFINITY = "GMAIL_SMARTADDRESS_EXPAND_AFFINITY"
    ASSISTANT_OPA_AFFINITY = "ASSISTANT_OPA_AFFINITY"
    POLYGLOT_AFFINITY = "POLYGLOT_AFFINITY"
    TRANSLATION_MEMORY_MANAGER_AFFINITY = "TRANSLATION_MEMORY_MANAGER_AFFINITY"
    THREADIT_AFFINITY = "THREADIT_AFFINITY"
    RESOURCE_SYMPHONY_AFFINITY = "RESOURCE_SYMPHONY_AFFINITY"
    HOUSEHOLD_CONTACTS_PICKER_AFFINITY = "HOUSEHOLD_CONTACTS_PICKER_AFFINITY"
    L10N_INFRA_SHARED_AFFINITY = "L10N_INFRA_SHARED_AFFINITY"
    WORK_TRACKER_AFFINITY = "WORK_TRACKER_AFFINITY"
    ARIANE_AFFINITY = "ARIANE_AFFINITY"
    DRIVE_ROOM_AFFINITY = "DRIVE_ROOM_AFFINITY"
    MOMA_SEARCH_AFFINITY = "MOMA_SEARCH_AFFINITY"
    COLAB_INTERNAL_AFFINITY = "COLAB_INTERNAL_AFFINITY"
    COLAB_EXTERNAL_AFFINITY = "COLAB_EXTERNAL_AFFINITY"
    TALENT_GROW_AFFINITY = "TALENT_GROW_AFFINITY"
    SOCIAL_CONNECTION_CHECKER_AFFINITY = "SOCIAL_CONNECTION_CHECKER_AFFINITY"
    GMS_PEOPLE_AFFINITY = "GMS_PEOPLE_AFFINITY"
    ROCKET_LABS_AFFINITY = "ROCKET_LABS_AFFINITY"
    DYNAMITE_ROOM_AND_INDIVIDUAL_ONLY_AFFINITY = "DYNAMITE_ROOM_AND_INDIVIDUAL_ONLY_AFFINITY"
    TEZ_PHONE_SEARCH_AFFINITY = "TEZ_PHONE_SEARCH_AFFINITY"
    MY_GOOGLE_FAMILIES_AFFINITY = "MY_GOOGLE_FAMILIES_AFFINITY"
    DYNAMITE_UNIFIED_AFFINITY = "DYNAMITE_UNIFIED_AFFINITY"
    SHORTCUT_SERVER_AFFINITY = "SHORTCUT_SERVER_AFFINITY"
    LEGAL_CONTRACTS_AFFINITY = "LEGAL_CONTRACTS_AFFINITY"
    CALENDAR_WEB_AFFINITY = "CALENDAR_WEB_AFFINITY"
    DATA_CATALOG_AFFINITY = "DATA_CATALOG_AFFINITY"
    BRIEF_API_AFFINITY = "BRIEF_API_AFFINITY"
    HARDWARE_MFG_DATA_VENUS_AFFINITY = "HARDWARE_MFG_DATA_VENUS_AFFINITY"
    BETTERBUG_AFFINITY = "BETTERBUG_AFFINITY"
    DCMS_AFFINITY = "DCMS_AFFINITY"
    PLAY_BOOKS_PUBENG_AFFINITY = "PLAY_BOOKS_PUBENG_AFFINITY"
    YAQS_AFFINITY = "YAQS_AFFINITY"
    RESPONSIBLE_FEATURE_ACCESS_AFFINITY = "RESPONSIBLE_FEATURE_ACCESS_AFFINITY"
    PROSPER_AFFINITY = "PROSPER_AFFINITY"
    PEOPLE_TO_ADD_BIRTHDAY_FOR_AFFINITY = "PEOPLE_TO_ADD_BIRTHDAY_FOR_AFFINITY"
    FLOURISH_AFFINITY = "FLOURISH_AFFINITY"
    CAMPAIGN_MANAGEMENT_TOOL_AFFINITY = "CAMPAIGN_MANAGEMENT_TOOL_AFFINITY"
    RECORDER_AFFINITY = "RECORDER_AFFINITY"
    PERSONAL_SUGGEST_FIRST_HOP_SOCIAL_VICINITY = "PERSONAL_SUGGEST_FIRST_HOP_SOCIAL_VICINITY"
    PERSONAL_SUGGEST_EMAIL_AUTOCOMPLETE_SCORE = "PERSONAL_SUGGEST_EMAIL_AUTOCOMPLETE_SCORE"
    CLASSROOM_SEARCH_AFFINITY = "CLASSROOM_SEARCH_AFFINITY"
    HIRING_AFFINITY = "HIRING_AFFINITY"
    DATACENTER_SOFTWARE_AFFINITY = "DATACENTER_SOFTWARE_AFFINITY"
    PHOTOS_INVITE_AFFINITY = "PHOTOS_INVITE_AFFINITY"
    PHOTOS_PARTNER_SHARING_AFFINITY = "PHOTOS_PARTNER_SHARING_AFFINITY"
    MARKETING_WORKFLOWS_AFFINITY = "MARKETING_WORKFLOWS_AFFINITY"
    INTROSPECT_AFFINITY = "INTROSPECT_AFFINITY"
    YOUTUBE_PARENT_TOOLS_AFFINITY = "YOUTUBE_PARENT_TOOLS_AFFINITY"
    RELIABILITY_INSIGHTS_PST_AFFINITY = "RELIABILITY_INSIGHTS_PST_AFFINITY"
    GMAIL_ANDROID_AFFINITY = "GMAIL_ANDROID_AFFINITY"
    CUSTOMER_CARE_PORTAL_AFFINITY = "CUSTOMER_CARE_PORTAL_AFFINITY"
    MOMAHOME3C_AFFINITY = "MOMAHOME_3C_AFFINITY"
    DIGITAL_CAR_KEY_AFFINITY = "DIGITAL_CAR_KEY_AFFINITY"
    PLAY_BOOKS_DISTRIBUTION_AFFINITY = "PLAY_BOOKS_DISTRIBUTION_AFFINITY"
    GOOGLE_ASSIGNMENTS_AFFINITY = "GOOGLE_ASSIGNMENTS_AFFINITY"
    TEST_FUSION_AFFINITY = "TEST_FUSION_AFFINITY"
    PRODUCTION2020UIE_AFFINITY = "PRODUCTION2020_UIE_AFFINITY"
    SPEAKEASY_AFFINITY = "SPEAKEASY_AFFINITY"
    DOCS_TASKS_AFFINITY = "DOCS_TASKS_AFFINITY"
    DYNAMITE_SEARCH_AFFINITY = "DYNAMITE_SEARCH_AFFINITY"
    GPAY_RELEASE_OPS_AFFINITY = "GPAY_RELEASE_OPS_AFFINITY"
    VOICE_PBX_AFFINITY = "VOICE_PBX_AFFINITY"
    VOICE_WEB_AFFINITY = "VOICE_WEB_AFFINITY"
    SKILLSSTACK_AFFINITY = "SKILLSSTACK_AFFINITY"
    WHOSTORY_AFFINITY = "WHOSTORY_AFFINITY"
    PHOTOS_PARTNER_SHARING_EMAIL_ONLY = "PHOTOS_PARTNER_SHARING_EMAIL_ONLY"
    MEMORIZE_AFFINITY = "MEMORIZE_AFFINITY"
    BETTANY_AFFINITY = "BETTANY_AFFINITY"
    BASECAMP_AFFINITY = "BASECAMP_AFFINITY"
    DRIVE_SEARCH_FILTER_AFFINITY = "DRIVE_SEARCH_FILTER_AFFINITY"
    CULTURE_EVENTS_CALENDAR_AFFINITY = "CULTURE_EVENTS_CALENDAR_AFFINITY"
    DATABRIDGE_CONSOLE_AFFINITY = "DATABRIDGE_CONSOLE_AFFINITY"
    COMMSTAR_AFFINITY = "COMMSTAR_AFFINITY"
    CDDB_AFFINITY = "CDDB_AFFINITY"
    DATA_STUDIO_SPACES_AFFINITY = "DATA_STUDIO_SPACES_AFFINITY"
    SOJI_AFFINITY = "SOJI_AFFINITY"
    PLAY_MOVIES_ANDROID_AFFINITY = "PLAY_MOVIES_ANDROID_AFFINITY"
    DATA_STUDIO_DOMAIN_ONLY_AFFINITY = "DATA_STUDIO_DOMAIN_ONLY_AFFINITY"
    MONOSPACE_AFFINITY = "MONOSPACE_AFFINITY"
    MY_ACCOUNT_AFFINITY = "MY_ACCOUNT_AFFINITY"
    NUDGEIT_CAMPAIGN_MANAGER_AFFINITY = "NUDGEIT_CAMPAIGN_MANAGER_AFFINITY"
    LEGAL_CONTRACTS_EXTERNAL_AFFINITY = "LEGAL_CONTRACTS_EXTERNAL_AFFINITY"
    CONTACTS_TO_STAR_AFFINITY = "CONTACTS_TO_STAR_AFFINITY"
    DECS_AFFINITY = "DECS_AFFINITY"
    GSOX_MOCHI_AFFINITY = "GSOX_MOCHI_AFFINITY"
    MEET_AFFINITY = "MEET_AFFINITY"
    PMW_TI_AFFINITY = "PMW_TI_AFFINITY"
    DRIVE_SEARCH_FILTER_PERSON_ONLY = "DRIVE_SEARCH_FILTER_PERSON_ONLY"
    ACCESSIBILITY_TRACKER_AFFINITY = "ACCESSIBILITY_TRACKER_AFFINITY"
    PLX_DATASOURCE_AFFINITY = "PLX_DATASOURCE_AFFINITY"
    DUCKIEWEB_AFFINITY = "DUCKIEWEB_AFFINITY"
    MEET_CALLING_AFFINITY = "MEET_CALLING_AFFINITY"
    MATTERSPACE_AFFINITY = "MATTERSPACE_AFFINITY"
    TRUSTED_CONTACTS_OOBE_AFFINITY = "TRUSTED_CONTACTS_OOBE_AFFINITY"
    REFERRALS_AFFINITY = "REFERRALS_AFFINITY"
    WAYMO_TRIAGE_TOOLING_AFFINITY = "WAYMO_TRIAGE_TOOLING_AFFINITY"
    DATA_STUDIO_GAIA_ONLY_AFFINITY = "DATA_STUDIO_GAIA_ONLY_AFFINITY"
    TWENTYPERCENT_JOBPOSTINGS_AFFINITY = "TWENTYPERCENT_JOBPOSTINGS_AFFINITY"
    ENGAGEMENTS_AFFINITY = "ENGAGEMENTS_AFFINITY"
    TRUSTED_CONTACTS_FL_AFFINITY = "TRUSTED_CONTACTS_FL_AFFINITY"
    CALENDAR_WEB_TEAM_MEMBERS_AFFINITY = "CALENDAR_WEB_TEAM_MEMBERS_AFFINITY"
    CLOUDCONNECT_AFFINITY = "CLOUDCONNECT_AFFINITY"
    PERSONAL_AGENT_AFFINITY = "PERSONAL_AGENT_AFFINITY"
    MOBILE_HARNESS_AFFINITY = "MOBILE_HARNESS_AFFINITY"
    LOOKER_STUDIO_PRO_AFFINITY = "LOOKER_STUDIO_PRO_AFFINITY"
    SUPPORT_CLASSIFICATION_UI_AFFINITY = "SUPPORT_CLASSIFICATION_UI_AFFINITY"
    NOTEBOOKLM_AFFINITY = "NOTEBOOKLM_AFFINITY"
    PLAYSPACE_LABS_AFFINITY = "PLAYSPACE_LABS_AFFINITY"
    ZOMBIE_CLOUD_AFFINITY = "ZOMBIE_CLOUD_AFFINITY"
    RELATIONSHIPS_AFFINITY = "RELATIONSHIPS_AFFINITY"
    APPS_WORKFLOW_AFFINITY = "APPS_WORKFLOW_AFFINITY"

    def visit(
        self,
        affinity_type_unknown: typing.Callable[[], T_Result],
        email_autocomplete: typing.Callable[[], T_Result],
        contacts_plus_frequently_contacted: typing.Callable[[], T_Result],
        chat_autocomplete: typing.Callable[[], T_Result],
        gplus_autocomplete: typing.Callable[[], T_Result],
        glass_affinity: typing.Callable[[], T_Result],
        people_autocomplete_social: typing.Callable[[], T_Result],
        field_autocomplete_social: typing.Callable[[], T_Result],
        contacts_plus_email: typing.Callable[[], T_Result],
        photos_people_to_share_with_suggestions: typing.Callable[[], T_Result],
        photos_fields_to_share_with_suggestions: typing.Callable[[], T_Result],
        inbox_affinity: typing.Callable[[], T_Result],
        dynamite_affinity: typing.Callable[[], T_Result],
        photos_suggestions_affinity: typing.Callable[[], T_Result],
        photos_suggested_targets: typing.Callable[[], T_Result],
        photos_assistant_suggestions_affinity: typing.Callable[[], T_Result],
        drive_autocomplete: typing.Callable[[], T_Result],
        wallet_people_to_pay_suggestions: typing.Callable[[], T_Result],
        contacts_plus_contact_centric: typing.Callable[[], T_Result],
        pomeroy_affinity: typing.Callable[[], T_Result],
        calendar_affinity: typing.Callable[[], T_Result],
        spaces_app_people_affinity: typing.Callable[[], T_Result],
        homeroom_affinity: typing.Callable[[], T_Result],
        people_playground_affinity: typing.Callable[[], T_Result],
        family_affinity: typing.Callable[[], T_Result],
        contacts_assistant_suggested_contacts: typing.Callable[[], T_Result],
        trips_affinity: typing.Callable[[], T_Result],
        google_voice_affinity: typing.Callable[[], T_Result],
        photos_face_affinity: typing.Callable[[], T_Result],
        g3doc_autocomplete: typing.Callable[[], T_Result],
        loupe_suggestions_affinity: typing.Callable[[], T_Result],
        maps_sharing_affinity: typing.Callable[[], T_Result],
        cloud_search_affinity: typing.Callable[[], T_Result],
        youtube_unplugged: typing.Callable[[], T_Result],
        jam_affinity: typing.Callable[[], T_Result],
        item_suggest_affinity: typing.Callable[[], T_Result],
        issue_tracker_affinity: typing.Callable[[], T_Result],
        apps_assistant_affinity: typing.Callable[[], T_Result],
        apdl_contact_centric_default_affinity: typing.Callable[[], T_Result],
        apdl_profile_centric_default_affinity: typing.Callable[[], T_Result],
        social_recovery: typing.Callable[[], T_Result],
        tez_affinity: typing.Callable[[], T_Result],
        news_affinity: typing.Callable[[], T_Result],
        allo_affinity: typing.Callable[[], T_Result],
        gplus_people_recommendations: typing.Callable[[], T_Result],
        gplus_people_recommendations_same_domain: typing.Callable[[], T_Result],
        drive_affinity: typing.Callable[[], T_Result],
        podium_affinity: typing.Callable[[], T_Result],
        zoom_sights_email_affinity: typing.Callable[[], T_Result],
        airdrome_affinity: typing.Callable[[], T_Result],
        hangouts_meet_affinity: typing.Callable[[], T_Result],
        gallery_affinity: typing.Callable[[], T_Result],
        agsa_affinity: typing.Callable[[], T_Result],
        pay_affinity: typing.Callable[[], T_Result],
        saves_affinity: typing.Callable[[], T_Result],
        jasper_affinity: typing.Callable[[], T_Result],
        google_home_app_affinity: typing.Callable[[], T_Result],
        topaz_teams_affinity: typing.Callable[[], T_Result],
        dynamite_out_of_domain_affinity: typing.Callable[[], T_Result],
        google_voice_siri_extension_affinity: typing.Callable[[], T_Result],
        course_kit_affinity: typing.Callable[[], T_Result],
        forms_affinity: typing.Callable[[], T_Result],
        novitas_affinity: typing.Callable[[], T_Result],
        gti_peer_interactions_affinity: typing.Callable[[], T_Result],
        android_emergency_affinity: typing.Callable[[], T_Result],
        data_studio_affinity: typing.Callable[[], T_Result],
        spur_affinity: typing.Callable[[], T_Result],
        play_games_services_affinity: typing.Callable[[], T_Result],
        groups_add_member_affinity: typing.Callable[[], T_Result],
        duo_affinity: typing.Callable[[], T_Result],
        my_business_affinity: typing.Callable[[], T_Result],
        gmail_compose: typing.Callable[[], T_Result],
        non_gplus_affinity: typing.Callable[[], T_Result],
        abuse_affinity: typing.Callable[[], T_Result],
        abuse_affinity_lite: typing.Callable[[], T_Result],
        calendar_peek_affinity: typing.Callable[[], T_Result],
        hub_call_affinity: typing.Callable[[], T_Result],
        gsuite_workflow_affinity: typing.Callable[[], T_Result],
        vr_poly_pro_affinity: typing.Callable[[], T_Result],
        tasks_affinity: typing.Callable[[], T_Result],
        google_one_affinity: typing.Callable[[], T_Result],
        travel_affinity: typing.Callable[[], T_Result],
        geo_discovery_follow_affinity: typing.Callable[[], T_Result],
        gmail_web_affinity: typing.Callable[[], T_Result],
        assistant_settings_web_ui_affinity: typing.Callable[[], T_Result],
        artifex_affinity: typing.Callable[[], T_Result],
        contact_store_default_affinity: typing.Callable[[], T_Result],
        contact_store_self_exclusive: typing.Callable[[], T_Result],
        photos_face_stale_affinity: typing.Callable[[], T_Result],
        landspeeder_affinity: typing.Callable[[], T_Result],
        google_fi_affinity: typing.Callable[[], T_Result],
        contacts_plus_domain_only: typing.Callable[[], T_Result],
        photos_suggested_targets_in_app_only: typing.Callable[[], T_Result],
        society_affinity: typing.Callable[[], T_Result],
        nandhi_test_scheduler_affinity: typing.Callable[[], T_Result],
        hijacking_high_risk_affinity: typing.Callable[[], T_Result],
        truecolours_affinity: typing.Callable[[], T_Result],
        espresso_affinity: typing.Callable[[], T_Result],
        tag_affinity: typing.Callable[[], T_Result],
        corpbot_affinity: typing.Callable[[], T_Result],
        shopping_list_affinity: typing.Callable[[], T_Result],
        integration_platform_affinity: typing.Callable[[], T_Result],
        hot_orders_ui_affinity: typing.Callable[[], T_Result],
        telly_mobile_app_affinity: typing.Callable[[], T_Result],
        nga_suggestion_resolution_affinity: typing.Callable[[], T_Result],
        duc_companion_affinity: typing.Callable[[], T_Result],
        tog_affinity: typing.Callable[[], T_Result],
        android_system_intelligence_affinity: typing.Callable[[], T_Result],
        earth_affinity: typing.Callable[[], T_Result],
        shortcut_affinity: typing.Callable[[], T_Result],
        chrome_os_scaling_affinity: typing.Callable[[], T_Result],
        showtime_affinity: typing.Callable[[], T_Result],
        play_games_services_experimental: typing.Callable[[], T_Result],
        guppeeps_affinity: typing.Callable[[], T_Result],
        nest_affinity: typing.Callable[[], T_Result],
        blogger_affinity: typing.Callable[[], T_Result],
        individual_outgoing_interactions_recency_rank: typing.Callable[[], T_Result],
        assistant_toolchain_affinity: typing.Callable[[], T_Result],
        chat_conserver_favorite_contacts_affinity: typing.Callable[[], T_Result],
        chat_conserver_invitee_affinity: typing.Callable[[], T_Result],
        gantry_affinity: typing.Callable[[], T_Result],
        kintaro_affinity: typing.Callable[[], T_Result],
        keep_affinity: typing.Callable[[], T_Result],
        incidentflow_affinity: typing.Callable[[], T_Result],
        drive_mention_affinity: typing.Callable[[], T_Result],
        drive_lookup_affinity: typing.Callable[[], T_Result],
        podcasts_manager_affinity: typing.Callable[[], T_Result],
        email_autocomplete_gg: typing.Callable[[], T_Result],
        one_reviewer_tool_affinity: typing.Callable[[], T_Result],
        assistant_family_vertical_affinity: typing.Callable[[], T_Result],
        stadia_affinity: typing.Callable[[], T_Result],
        atlas_affinity: typing.Callable[[], T_Result],
        constellation_affinity: typing.Callable[[], T_Result],
        coronado_affinity: typing.Callable[[], T_Result],
        wallet_golden_gate_affinity: typing.Callable[[], T_Result],
        pumice_affinity: typing.Callable[[], T_Result],
        demo_affinity_default_algo: typing.Callable[[], T_Result],
        demo_affinity_default_algo_domain_only: typing.Callable[[], T_Result],
        demo_affinity_email_algo: typing.Callable[[], T_Result],
        demo_affinity_email_algo_domain_only: typing.Callable[[], T_Result],
        backlight_affinity: typing.Callable[[], T_Result],
        dynamite_groups_affinity: typing.Callable[[], T_Result],
        dynamite_out_of_domain_groups_affinity: typing.Callable[[], T_Result],
        glossary_manager_affinity: typing.Callable[[], T_Result],
        onedev_workflow_affinity: typing.Callable[[], T_Result],
        gsuite_hub_call_affinity: typing.Callable[[], T_Result],
        avalanche_affinity: typing.Callable[[], T_Result],
        sandtrout_device_contacts_affinity: typing.Callable[[], T_Result],
        dynamite_room_affinity: typing.Callable[[], T_Result],
        deskbooking_affinity: typing.Callable[[], T_Result],
        tez_extended_affinity: typing.Callable[[], T_Result],
        drive_profile_only_affinity: typing.Callable[[], T_Result],
        offsec_affinity: typing.Callable[[], T_Result],
        google_home_family_affinity: typing.Callable[[], T_Result],
        onemarket_calendar_affinity: typing.Callable[[], T_Result],
        gpay_merchant_console_affinity: typing.Callable[[], T_Result],
        wordflow_affinity: typing.Callable[[], T_Result],
        youtube_creator_studio_affinity: typing.Callable[[], T_Result],
        bricks_affinity: typing.Callable[[], T_Result],
        bug_observer_affinity: typing.Callable[[], T_Result],
        alphaschedule_affinity: typing.Callable[[], T_Result],
        burrow_affinity: typing.Callable[[], T_Result],
        teamspaces_affinity: typing.Callable[[], T_Result],
        gmail_smartaddress_replace_affinity: typing.Callable[[], T_Result],
        gmail_smartaddress_expand_affinity: typing.Callable[[], T_Result],
        assistant_opa_affinity: typing.Callable[[], T_Result],
        polyglot_affinity: typing.Callable[[], T_Result],
        translation_memory_manager_affinity: typing.Callable[[], T_Result],
        threadit_affinity: typing.Callable[[], T_Result],
        resource_symphony_affinity: typing.Callable[[], T_Result],
        household_contacts_picker_affinity: typing.Callable[[], T_Result],
        l10n_infra_shared_affinity: typing.Callable[[], T_Result],
        work_tracker_affinity: typing.Callable[[], T_Result],
        ariane_affinity: typing.Callable[[], T_Result],
        drive_room_affinity: typing.Callable[[], T_Result],
        moma_search_affinity: typing.Callable[[], T_Result],
        colab_internal_affinity: typing.Callable[[], T_Result],
        colab_external_affinity: typing.Callable[[], T_Result],
        talent_grow_affinity: typing.Callable[[], T_Result],
        social_connection_checker_affinity: typing.Callable[[], T_Result],
        gms_people_affinity: typing.Callable[[], T_Result],
        rocket_labs_affinity: typing.Callable[[], T_Result],
        dynamite_room_and_individual_only_affinity: typing.Callable[[], T_Result],
        tez_phone_search_affinity: typing.Callable[[], T_Result],
        my_google_families_affinity: typing.Callable[[], T_Result],
        dynamite_unified_affinity: typing.Callable[[], T_Result],
        shortcut_server_affinity: typing.Callable[[], T_Result],
        legal_contracts_affinity: typing.Callable[[], T_Result],
        calendar_web_affinity: typing.Callable[[], T_Result],
        data_catalog_affinity: typing.Callable[[], T_Result],
        brief_api_affinity: typing.Callable[[], T_Result],
        hardware_mfg_data_venus_affinity: typing.Callable[[], T_Result],
        betterbug_affinity: typing.Callable[[], T_Result],
        dcms_affinity: typing.Callable[[], T_Result],
        play_books_pubeng_affinity: typing.Callable[[], T_Result],
        yaqs_affinity: typing.Callable[[], T_Result],
        responsible_feature_access_affinity: typing.Callable[[], T_Result],
        prosper_affinity: typing.Callable[[], T_Result],
        people_to_add_birthday_for_affinity: typing.Callable[[], T_Result],
        flourish_affinity: typing.Callable[[], T_Result],
        campaign_management_tool_affinity: typing.Callable[[], T_Result],
        recorder_affinity: typing.Callable[[], T_Result],
        personal_suggest_first_hop_social_vicinity: typing.Callable[[], T_Result],
        personal_suggest_email_autocomplete_score: typing.Callable[[], T_Result],
        classroom_search_affinity: typing.Callable[[], T_Result],
        hiring_affinity: typing.Callable[[], T_Result],
        datacenter_software_affinity: typing.Callable[[], T_Result],
        photos_invite_affinity: typing.Callable[[], T_Result],
        photos_partner_sharing_affinity: typing.Callable[[], T_Result],
        marketing_workflows_affinity: typing.Callable[[], T_Result],
        introspect_affinity: typing.Callable[[], T_Result],
        youtube_parent_tools_affinity: typing.Callable[[], T_Result],
        reliability_insights_pst_affinity: typing.Callable[[], T_Result],
        gmail_android_affinity: typing.Callable[[], T_Result],
        customer_care_portal_affinity: typing.Callable[[], T_Result],
        momahome3c_affinity: typing.Callable[[], T_Result],
        digital_car_key_affinity: typing.Callable[[], T_Result],
        play_books_distribution_affinity: typing.Callable[[], T_Result],
        google_assignments_affinity: typing.Callable[[], T_Result],
        test_fusion_affinity: typing.Callable[[], T_Result],
        production2020uie_affinity: typing.Callable[[], T_Result],
        speakeasy_affinity: typing.Callable[[], T_Result],
        docs_tasks_affinity: typing.Callable[[], T_Result],
        dynamite_search_affinity: typing.Callable[[], T_Result],
        gpay_release_ops_affinity: typing.Callable[[], T_Result],
        voice_pbx_affinity: typing.Callable[[], T_Result],
        voice_web_affinity: typing.Callable[[], T_Result],
        skillsstack_affinity: typing.Callable[[], T_Result],
        whostory_affinity: typing.Callable[[], T_Result],
        photos_partner_sharing_email_only: typing.Callable[[], T_Result],
        memorize_affinity: typing.Callable[[], T_Result],
        bettany_affinity: typing.Callable[[], T_Result],
        basecamp_affinity: typing.Callable[[], T_Result],
        drive_search_filter_affinity: typing.Callable[[], T_Result],
        culture_events_calendar_affinity: typing.Callable[[], T_Result],
        databridge_console_affinity: typing.Callable[[], T_Result],
        commstar_affinity: typing.Callable[[], T_Result],
        cddb_affinity: typing.Callable[[], T_Result],
        data_studio_spaces_affinity: typing.Callable[[], T_Result],
        soji_affinity: typing.Callable[[], T_Result],
        play_movies_android_affinity: typing.Callable[[], T_Result],
        data_studio_domain_only_affinity: typing.Callable[[], T_Result],
        monospace_affinity: typing.Callable[[], T_Result],
        my_account_affinity: typing.Callable[[], T_Result],
        nudgeit_campaign_manager_affinity: typing.Callable[[], T_Result],
        legal_contracts_external_affinity: typing.Callable[[], T_Result],
        contacts_to_star_affinity: typing.Callable[[], T_Result],
        decs_affinity: typing.Callable[[], T_Result],
        gsox_mochi_affinity: typing.Callable[[], T_Result],
        meet_affinity: typing.Callable[[], T_Result],
        pmw_ti_affinity: typing.Callable[[], T_Result],
        drive_search_filter_person_only: typing.Callable[[], T_Result],
        accessibility_tracker_affinity: typing.Callable[[], T_Result],
        plx_datasource_affinity: typing.Callable[[], T_Result],
        duckieweb_affinity: typing.Callable[[], T_Result],
        meet_calling_affinity: typing.Callable[[], T_Result],
        matterspace_affinity: typing.Callable[[], T_Result],
        trusted_contacts_oobe_affinity: typing.Callable[[], T_Result],
        referrals_affinity: typing.Callable[[], T_Result],
        waymo_triage_tooling_affinity: typing.Callable[[], T_Result],
        data_studio_gaia_only_affinity: typing.Callable[[], T_Result],
        twentypercent_jobpostings_affinity: typing.Callable[[], T_Result],
        engagements_affinity: typing.Callable[[], T_Result],
        trusted_contacts_fl_affinity: typing.Callable[[], T_Result],
        calendar_web_team_members_affinity: typing.Callable[[], T_Result],
        cloudconnect_affinity: typing.Callable[[], T_Result],
        personal_agent_affinity: typing.Callable[[], T_Result],
        mobile_harness_affinity: typing.Callable[[], T_Result],
        looker_studio_pro_affinity: typing.Callable[[], T_Result],
        support_classification_ui_affinity: typing.Callable[[], T_Result],
        notebooklm_affinity: typing.Callable[[], T_Result],
        playspace_labs_affinity: typing.Callable[[], T_Result],
        zombie_cloud_affinity: typing.Callable[[], T_Result],
        relationships_affinity: typing.Callable[[], T_Result],
        apps_workflow_affinity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.AFFINITY_TYPE_UNKNOWN:
            return affinity_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.EMAIL_AUTOCOMPLETE:
            return email_autocomplete()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_PLUS_FREQUENTLY_CONTACTED:
            return contacts_plus_frequently_contacted()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CHAT_AUTOCOMPLETE:
            return chat_autocomplete()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GPLUS_AUTOCOMPLETE:
            return gplus_autocomplete()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GLASS_AFFINITY:
            return glass_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PEOPLE_AUTOCOMPLETE_SOCIAL:
            return people_autocomplete_social()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.FIELD_AUTOCOMPLETE_SOCIAL:
            return field_autocomplete_social()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_PLUS_EMAIL:
            return contacts_plus_email()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_PEOPLE_TO_SHARE_WITH_SUGGESTIONS:
            return photos_people_to_share_with_suggestions()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_FIELDS_TO_SHARE_WITH_SUGGESTIONS:
            return photos_fields_to_share_with_suggestions()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.INBOX_AFFINITY:
            return inbox_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_AFFINITY:
            return dynamite_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_SUGGESTIONS_AFFINITY:
            return photos_suggestions_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_SUGGESTED_TARGETS:
            return photos_suggested_targets()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_ASSISTANT_SUGGESTIONS_AFFINITY:
            return photos_assistant_suggestions_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_AUTOCOMPLETE:
            return drive_autocomplete()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WALLET_PEOPLE_TO_PAY_SUGGESTIONS:
            return wallet_people_to_pay_suggestions()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_PLUS_CONTACT_CENTRIC:
            return contacts_plus_contact_centric()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.POMEROY_AFFINITY:
            return pomeroy_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CALENDAR_AFFINITY:
            return calendar_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SPACES_APP_PEOPLE_AFFINITY:
            return spaces_app_people_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HOMEROOM_AFFINITY:
            return homeroom_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PEOPLE_PLAYGROUND_AFFINITY:
            return people_playground_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.FAMILY_AFFINITY:
            return family_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_ASSISTANT_SUGGESTED_CONTACTS:
            return contacts_assistant_suggested_contacts()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRIPS_AFFINITY:
            return trips_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_VOICE_AFFINITY:
            return google_voice_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_FACE_AFFINITY:
            return photos_face_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.G3DOC_AUTOCOMPLETE:
            return g3doc_autocomplete()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.LOUPE_SUGGESTIONS_AFFINITY:
            return loupe_suggestions_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MAPS_SHARING_AFFINITY:
            return maps_sharing_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CLOUD_SEARCH_AFFINITY:
            return cloud_search_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.YOUTUBE_UNPLUGGED:
            return youtube_unplugged()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.JAM_AFFINITY:
            return jam_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ITEM_SUGGEST_AFFINITY:
            return item_suggest_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ISSUE_TRACKER_AFFINITY:
            return issue_tracker_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.APPS_ASSISTANT_AFFINITY:
            return apps_assistant_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.APDL_CONTACT_CENTRIC_DEFAULT_AFFINITY:
            return apdl_contact_centric_default_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.APDL_PROFILE_CENTRIC_DEFAULT_AFFINITY:
            return apdl_profile_centric_default_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SOCIAL_RECOVERY:
            return social_recovery()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TEZ_AFFINITY:
            return tez_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NEWS_AFFINITY:
            return news_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ALLO_AFFINITY:
            return allo_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GPLUS_PEOPLE_RECOMMENDATIONS:
            return gplus_people_recommendations()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GPLUS_PEOPLE_RECOMMENDATIONS_SAME_DOMAIN:
            return gplus_people_recommendations_same_domain()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_AFFINITY:
            return drive_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PODIUM_AFFINITY:
            return podium_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ZOOM_SIGHTS_EMAIL_AFFINITY:
            return zoom_sights_email_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.AIRDROME_AFFINITY:
            return airdrome_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HANGOUTS_MEET_AFFINITY:
            return hangouts_meet_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GALLERY_AFFINITY:
            return gallery_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.AGSA_AFFINITY:
            return agsa_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PAY_AFFINITY:
            return pay_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SAVES_AFFINITY:
            return saves_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.JASPER_AFFINITY:
            return jasper_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_HOME_APP_AFFINITY:
            return google_home_app_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TOPAZ_TEAMS_AFFINITY:
            return topaz_teams_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_OUT_OF_DOMAIN_AFFINITY:
            return dynamite_out_of_domain_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_VOICE_SIRI_EXTENSION_AFFINITY:
            return google_voice_siri_extension_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.COURSE_KIT_AFFINITY:
            return course_kit_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.FORMS_AFFINITY:
            return forms_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NOVITAS_AFFINITY:
            return novitas_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GTI_PEER_INTERACTIONS_AFFINITY:
            return gti_peer_interactions_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ANDROID_EMERGENCY_AFFINITY:
            return android_emergency_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATA_STUDIO_AFFINITY:
            return data_studio_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SPUR_AFFINITY:
            return spur_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAY_GAMES_SERVICES_AFFINITY:
            return play_games_services_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GROUPS_ADD_MEMBER_AFFINITY:
            return groups_add_member_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DUO_AFFINITY:
            return duo_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MY_BUSINESS_AFFINITY:
            return my_business_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMAIL_COMPOSE:
            return gmail_compose()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NON_GPLUS_AFFINITY:
            return non_gplus_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ABUSE_AFFINITY:
            return abuse_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ABUSE_AFFINITY_LITE:
            return abuse_affinity_lite()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CALENDAR_PEEK_AFFINITY:
            return calendar_peek_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HUB_CALL_AFFINITY:
            return hub_call_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GSUITE_WORKFLOW_AFFINITY:
            return gsuite_workflow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.VR_POLY_PRO_AFFINITY:
            return vr_poly_pro_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TASKS_AFFINITY:
            return tasks_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_ONE_AFFINITY:
            return google_one_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRAVEL_AFFINITY:
            return travel_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GEO_DISCOVERY_FOLLOW_AFFINITY:
            return geo_discovery_follow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMAIL_WEB_AFFINITY:
            return gmail_web_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ASSISTANT_SETTINGS_WEB_UI_AFFINITY:
            return assistant_settings_web_ui_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ARTIFEX_AFFINITY:
            return artifex_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACT_STORE_DEFAULT_AFFINITY:
            return contact_store_default_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACT_STORE_SELF_EXCLUSIVE:
            return contact_store_self_exclusive()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_FACE_STALE_AFFINITY:
            return photos_face_stale_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.LANDSPEEDER_AFFINITY:
            return landspeeder_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_FI_AFFINITY:
            return google_fi_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_PLUS_DOMAIN_ONLY:
            return contacts_plus_domain_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_SUGGESTED_TARGETS_IN_APP_ONLY:
            return photos_suggested_targets_in_app_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SOCIETY_AFFINITY:
            return society_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NANDHI_TEST_SCHEDULER_AFFINITY:
            return nandhi_test_scheduler_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HIJACKING_HIGH_RISK_AFFINITY:
            return hijacking_high_risk_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRUECOLOURS_AFFINITY:
            return truecolours_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ESPRESSO_AFFINITY:
            return espresso_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TAG_AFFINITY:
            return tag_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CORPBOT_AFFINITY:
            return corpbot_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SHOPPING_LIST_AFFINITY:
            return shopping_list_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.INTEGRATION_PLATFORM_AFFINITY:
            return integration_platform_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HOT_ORDERS_UI_AFFINITY:
            return hot_orders_ui_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TELLY_MOBILE_APP_AFFINITY:
            return telly_mobile_app_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NGA_SUGGESTION_RESOLUTION_AFFINITY:
            return nga_suggestion_resolution_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DUC_COMPANION_AFFINITY:
            return duc_companion_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TOG_AFFINITY:
            return tog_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ANDROID_SYSTEM_INTELLIGENCE_AFFINITY:
            return android_system_intelligence_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.EARTH_AFFINITY:
            return earth_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SHORTCUT_AFFINITY:
            return shortcut_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CHROME_OS_SCALING_AFFINITY:
            return chrome_os_scaling_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SHOWTIME_AFFINITY:
            return showtime_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAY_GAMES_SERVICES_EXPERIMENTAL:
            return play_games_services_experimental()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GUPPEEPS_AFFINITY:
            return guppeeps_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NEST_AFFINITY:
            return nest_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BLOGGER_AFFINITY:
            return blogger_affinity()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.INDIVIDUAL_OUTGOING_INTERACTIONS_RECENCY_RANK
        ):
            return individual_outgoing_interactions_recency_rank()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ASSISTANT_TOOLCHAIN_AFFINITY:
            return assistant_toolchain_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CHAT_CONSERVER_FAVORITE_CONTACTS_AFFINITY:
            return chat_conserver_favorite_contacts_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CHAT_CONSERVER_INVITEE_AFFINITY:
            return chat_conserver_invitee_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GANTRY_AFFINITY:
            return gantry_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.KINTARO_AFFINITY:
            return kintaro_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.KEEP_AFFINITY:
            return keep_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.INCIDENTFLOW_AFFINITY:
            return incidentflow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_MENTION_AFFINITY:
            return drive_mention_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_LOOKUP_AFFINITY:
            return drive_lookup_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PODCASTS_MANAGER_AFFINITY:
            return podcasts_manager_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.EMAIL_AUTOCOMPLETE_GG:
            return email_autocomplete_gg()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ONE_REVIEWER_TOOL_AFFINITY:
            return one_reviewer_tool_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ASSISTANT_FAMILY_VERTICAL_AFFINITY:
            return assistant_family_vertical_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.STADIA_AFFINITY:
            return stadia_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ATLAS_AFFINITY:
            return atlas_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONSTELLATION_AFFINITY:
            return constellation_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CORONADO_AFFINITY:
            return coronado_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WALLET_GOLDEN_GATE_AFFINITY:
            return wallet_golden_gate_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PUMICE_AFFINITY:
            return pumice_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DEMO_AFFINITY_DEFAULT_ALGO:
            return demo_affinity_default_algo()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DEMO_AFFINITY_DEFAULT_ALGO_DOMAIN_ONLY:
            return demo_affinity_default_algo_domain_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DEMO_AFFINITY_EMAIL_ALGO:
            return demo_affinity_email_algo()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DEMO_AFFINITY_EMAIL_ALGO_DOMAIN_ONLY:
            return demo_affinity_email_algo_domain_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BACKLIGHT_AFFINITY:
            return backlight_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_GROUPS_AFFINITY:
            return dynamite_groups_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_OUT_OF_DOMAIN_GROUPS_AFFINITY:
            return dynamite_out_of_domain_groups_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GLOSSARY_MANAGER_AFFINITY:
            return glossary_manager_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ONEDEV_WORKFLOW_AFFINITY:
            return onedev_workflow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GSUITE_HUB_CALL_AFFINITY:
            return gsuite_hub_call_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.AVALANCHE_AFFINITY:
            return avalanche_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SANDTROUT_DEVICE_CONTACTS_AFFINITY:
            return sandtrout_device_contacts_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_ROOM_AFFINITY:
            return dynamite_room_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DESKBOOKING_AFFINITY:
            return deskbooking_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TEZ_EXTENDED_AFFINITY:
            return tez_extended_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_PROFILE_ONLY_AFFINITY:
            return drive_profile_only_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.OFFSEC_AFFINITY:
            return offsec_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_HOME_FAMILY_AFFINITY:
            return google_home_family_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ONEMARKET_CALENDAR_AFFINITY:
            return onemarket_calendar_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GPAY_MERCHANT_CONSOLE_AFFINITY:
            return gpay_merchant_console_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WORDFLOW_AFFINITY:
            return wordflow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.YOUTUBE_CREATOR_STUDIO_AFFINITY:
            return youtube_creator_studio_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BRICKS_AFFINITY:
            return bricks_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BUG_OBSERVER_AFFINITY:
            return bug_observer_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ALPHASCHEDULE_AFFINITY:
            return alphaschedule_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BURROW_AFFINITY:
            return burrow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TEAMSPACES_AFFINITY:
            return teamspaces_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMAIL_SMARTADDRESS_REPLACE_AFFINITY:
            return gmail_smartaddress_replace_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMAIL_SMARTADDRESS_EXPAND_AFFINITY:
            return gmail_smartaddress_expand_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ASSISTANT_OPA_AFFINITY:
            return assistant_opa_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.POLYGLOT_AFFINITY:
            return polyglot_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRANSLATION_MEMORY_MANAGER_AFFINITY:
            return translation_memory_manager_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.THREADIT_AFFINITY:
            return threadit_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.RESOURCE_SYMPHONY_AFFINITY:
            return resource_symphony_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HOUSEHOLD_CONTACTS_PICKER_AFFINITY:
            return household_contacts_picker_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.L10N_INFRA_SHARED_AFFINITY:
            return l10n_infra_shared_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WORK_TRACKER_AFFINITY:
            return work_tracker_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ARIANE_AFFINITY:
            return ariane_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_ROOM_AFFINITY:
            return drive_room_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MOMA_SEARCH_AFFINITY:
            return moma_search_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.COLAB_INTERNAL_AFFINITY:
            return colab_internal_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.COLAB_EXTERNAL_AFFINITY:
            return colab_external_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TALENT_GROW_AFFINITY:
            return talent_grow_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SOCIAL_CONNECTION_CHECKER_AFFINITY:
            return social_connection_checker_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMS_PEOPLE_AFFINITY:
            return gms_people_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ROCKET_LABS_AFFINITY:
            return rocket_labs_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_ROOM_AND_INDIVIDUAL_ONLY_AFFINITY:
            return dynamite_room_and_individual_only_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TEZ_PHONE_SEARCH_AFFINITY:
            return tez_phone_search_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MY_GOOGLE_FAMILIES_AFFINITY:
            return my_google_families_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_UNIFIED_AFFINITY:
            return dynamite_unified_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SHORTCUT_SERVER_AFFINITY:
            return shortcut_server_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.LEGAL_CONTRACTS_AFFINITY:
            return legal_contracts_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CALENDAR_WEB_AFFINITY:
            return calendar_web_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATA_CATALOG_AFFINITY:
            return data_catalog_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BRIEF_API_AFFINITY:
            return brief_api_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HARDWARE_MFG_DATA_VENUS_AFFINITY:
            return hardware_mfg_data_venus_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BETTERBUG_AFFINITY:
            return betterbug_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DCMS_AFFINITY:
            return dcms_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAY_BOOKS_PUBENG_AFFINITY:
            return play_books_pubeng_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.YAQS_AFFINITY:
            return yaqs_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.RESPONSIBLE_FEATURE_ACCESS_AFFINITY:
            return responsible_feature_access_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PROSPER_AFFINITY:
            return prosper_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PEOPLE_TO_ADD_BIRTHDAY_FOR_AFFINITY:
            return people_to_add_birthday_for_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.FLOURISH_AFFINITY:
            return flourish_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CAMPAIGN_MANAGEMENT_TOOL_AFFINITY:
            return campaign_management_tool_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.RECORDER_AFFINITY:
            return recorder_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PERSONAL_SUGGEST_FIRST_HOP_SOCIAL_VICINITY:
            return personal_suggest_first_hop_social_vicinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PERSONAL_SUGGEST_EMAIL_AUTOCOMPLETE_SCORE:
            return personal_suggest_email_autocomplete_score()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CLASSROOM_SEARCH_AFFINITY:
            return classroom_search_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.HIRING_AFFINITY:
            return hiring_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATACENTER_SOFTWARE_AFFINITY:
            return datacenter_software_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_INVITE_AFFINITY:
            return photos_invite_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_PARTNER_SHARING_AFFINITY:
            return photos_partner_sharing_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MARKETING_WORKFLOWS_AFFINITY:
            return marketing_workflows_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.INTROSPECT_AFFINITY:
            return introspect_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.YOUTUBE_PARENT_TOOLS_AFFINITY:
            return youtube_parent_tools_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.RELIABILITY_INSIGHTS_PST_AFFINITY:
            return reliability_insights_pst_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GMAIL_ANDROID_AFFINITY:
            return gmail_android_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CUSTOMER_CARE_PORTAL_AFFINITY:
            return customer_care_portal_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MOMAHOME3C_AFFINITY:
            return momahome3c_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DIGITAL_CAR_KEY_AFFINITY:
            return digital_car_key_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAY_BOOKS_DISTRIBUTION_AFFINITY:
            return play_books_distribution_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GOOGLE_ASSIGNMENTS_AFFINITY:
            return google_assignments_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TEST_FUSION_AFFINITY:
            return test_fusion_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PRODUCTION2020UIE_AFFINITY:
            return production2020uie_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SPEAKEASY_AFFINITY:
            return speakeasy_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DOCS_TASKS_AFFINITY:
            return docs_tasks_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DYNAMITE_SEARCH_AFFINITY:
            return dynamite_search_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GPAY_RELEASE_OPS_AFFINITY:
            return gpay_release_ops_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.VOICE_PBX_AFFINITY:
            return voice_pbx_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.VOICE_WEB_AFFINITY:
            return voice_web_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SKILLSSTACK_AFFINITY:
            return skillsstack_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WHOSTORY_AFFINITY:
            return whostory_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PHOTOS_PARTNER_SHARING_EMAIL_ONLY:
            return photos_partner_sharing_email_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MEMORIZE_AFFINITY:
            return memorize_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BETTANY_AFFINITY:
            return bettany_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.BASECAMP_AFFINITY:
            return basecamp_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_SEARCH_FILTER_AFFINITY:
            return drive_search_filter_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CULTURE_EVENTS_CALENDAR_AFFINITY:
            return culture_events_calendar_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATABRIDGE_CONSOLE_AFFINITY:
            return databridge_console_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.COMMSTAR_AFFINITY:
            return commstar_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CDDB_AFFINITY:
            return cddb_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATA_STUDIO_SPACES_AFFINITY:
            return data_studio_spaces_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SOJI_AFFINITY:
            return soji_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAY_MOVIES_ANDROID_AFFINITY:
            return play_movies_android_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATA_STUDIO_DOMAIN_ONLY_AFFINITY:
            return data_studio_domain_only_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MONOSPACE_AFFINITY:
            return monospace_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MY_ACCOUNT_AFFINITY:
            return my_account_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NUDGEIT_CAMPAIGN_MANAGER_AFFINITY:
            return nudgeit_campaign_manager_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.LEGAL_CONTRACTS_EXTERNAL_AFFINITY:
            return legal_contracts_external_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CONTACTS_TO_STAR_AFFINITY:
            return contacts_to_star_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DECS_AFFINITY:
            return decs_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.GSOX_MOCHI_AFFINITY:
            return gsox_mochi_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MEET_AFFINITY:
            return meet_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PMW_TI_AFFINITY:
            return pmw_ti_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DRIVE_SEARCH_FILTER_PERSON_ONLY:
            return drive_search_filter_person_only()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ACCESSIBILITY_TRACKER_AFFINITY:
            return accessibility_tracker_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLX_DATASOURCE_AFFINITY:
            return plx_datasource_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DUCKIEWEB_AFFINITY:
            return duckieweb_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MEET_CALLING_AFFINITY:
            return meet_calling_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MATTERSPACE_AFFINITY:
            return matterspace_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRUSTED_CONTACTS_OOBE_AFFINITY:
            return trusted_contacts_oobe_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.REFERRALS_AFFINITY:
            return referrals_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.WAYMO_TRIAGE_TOOLING_AFFINITY:
            return waymo_triage_tooling_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.DATA_STUDIO_GAIA_ONLY_AFFINITY:
            return data_studio_gaia_only_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TWENTYPERCENT_JOBPOSTINGS_AFFINITY:
            return twentypercent_jobpostings_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ENGAGEMENTS_AFFINITY:
            return engagements_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.TRUSTED_CONTACTS_FL_AFFINITY:
            return trusted_contacts_fl_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CALENDAR_WEB_TEAM_MEMBERS_AFFINITY:
            return calendar_web_team_members_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.CLOUDCONNECT_AFFINITY:
            return cloudconnect_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PERSONAL_AGENT_AFFINITY:
            return personal_agent_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.MOBILE_HARNESS_AFFINITY:
            return mobile_harness_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.LOOKER_STUDIO_PRO_AFFINITY:
            return looker_studio_pro_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.SUPPORT_CLASSIFICATION_UI_AFFINITY:
            return support_classification_ui_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.NOTEBOOKLM_AFFINITY:
            return notebooklm_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.PLAYSPACE_LABS_AFFINITY:
            return playspace_labs_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.ZOMBIE_CLOUD_AFFINITY:
            return zombie_cloud_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.RELATIONSHIPS_AFFINITY:
            return relationships_affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType.APPS_WORKFLOW_AFFINITY:
            return apps_workflow_affinity()
