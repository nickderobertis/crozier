

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageGraphBfgTripleProvenanceAccessRequired(enum.StrEnum):
    """
    Data providers shall use this to specify access requirement.
    """

    ACCESS_REQUIREMENT_UNSPECIFIED = "ACCESS_REQUIREMENT_UNSPECIFIED"
    LEGACY_RESTRICTION = "LEGACY_RESTRICTION"
    LEGAL_UNSERVABLE_UNTIL_FURTHER_REVIEW = "LEGAL_UNSERVABLE_UNTIL_FURTHER_REVIEW"
    CONTRACTUAL_PRERELEASE_MUSIC_DATA = "CONTRACTUAL_PRERELEASE_MUSIC_DATA"
    CONTRACTUAL_PRERELEASE_MUSIC_DATA_GPM = "CONTRACTUAL_PRERELEASE_MUSIC_DATA_GPM"
    CONTRACTUAL_STATS_LLC_DATA = "CONTRACTUAL_STATS_LLC_DATA"
    LEGAL_PUBLIC_DOMAIN_US = "LEGAL_PUBLIC_DOMAIN_US"
    LEGAL_GEO_NOT_SERVABLE_IN_CHINA = "LEGAL_GEO_NOT_SERVABLE_IN_CHINA"
    ACCESS_REQUIREMENT_OUT_OF_RANGE = "ACCESS_REQUIREMENT_OUT_OF_RANGE"
    SPII_SEARCH_PUBLIC_INTEREST = "SPII_SEARCH_PUBLIC_INTEREST"
    SPII_KGO = "SPII_KGO"
    SPII_WALDREF = "SPII_WALDREF"
    CONTRACTUAL_OPTA_DATA_MIGRATION = "CONTRACTUAL_OPTA_DATA_MIGRATION"
    CONTRACTUAL_STATS_DATA_MIGRATION = "CONTRACTUAL_STATS_DATA_MIGRATION"
    TECHNICAL_DEBT_SIRIUS_MIGRATION = "TECHNICAL_DEBT_SIRIUS_MIGRATION"
    TECHNICAL_IN_DEVELOPMENT_GEO_KG_UGC = "TECHNICAL_IN_DEVELOPMENT_GEO_KG_UGC"
    MOMA_RESTRICTED_TVC = "MOMA_RESTRICTED_TVC"
    MOMA_UNRESTRICTED_TVC = "MOMA_UNRESTRICTED_TVC"
    MOMA_FTE = "MOMA_FTE"
    AOG_TEST_DATA = "AOG_TEST_DATA"
    CONTRACTUAL_NETFLIX_DATA = "CONTRACTUAL_NETFLIX_DATA"
    CONTRACTUAL_NETFLIX_GRACENOTE = "CONTRACTUAL_NETFLIX_GRACENOTE"
    CONTRACTUAL_SPOTIFY_PODCAST_DATA = "CONTRACTUAL_SPOTIFY_PODCAST_DATA"
    CONTRACTUAL_IPG_DATA = "CONTRACTUAL_IPG_DATA"
    CONTRACTUAL_YOUVIEW_DATA = "CONTRACTUAL_YOUVIEW_DATA"
    CONTRACTUAL_YOUTUBE_ALC_DATA = "CONTRACTUAL_YOUTUBE_ALC_DATA"
    CREATOR_PRESENCE_DATA = "CREATOR_PRESENCE_DATA"
    YOUTUBE_PODCASTS_DATA = "YOUTUBE_PODCASTS_DATA"
    TECHNICAL_UNRECONCILED_MEDIA_ACTION = "TECHNICAL_UNRECONCILED_MEDIA_ACTION"
    CONTRACTUAL_AUDIBLE_DATA = "CONTRACTUAL_AUDIBLE_DATA"
    CONTRACTUAL_SEARCH_NETFLIX_DATA = "CONTRACTUAL_SEARCH_NETFLIX_DATA"
    CONTRACTUAL_ASSISTANT_MEDIA_ACTIONS = "CONTRACTUAL_ASSISTANT_MEDIA_ACTIONS"
    CONTRACTUAL_ANDROID_TV_NETFLIX_DATA = "CONTRACTUAL_ANDROID_TV_NETFLIX_DATA"
    CONTRACTUAL_GOOGLE_PLAY_MOVIES_DATA = "CONTRACTUAL_GOOGLE_PLAY_MOVIES_DATA"
    CONTRACTUAL_RANKING_PROVIDER_POPULARITY_DATA = "CONTRACTUAL_RANKING_PROVIDER_POPULARITY_DATA"
    CONTRACTUAL_CARBON_INDEX_DATA = "CONTRACTUAL_CARBON_INDEX_DATA"
    CONTRACTUAL_CARBON_INDEX_APP = "CONTRACTUAL_CARBON_INDEX_APP"
    TRAVEL_ACTIVITY_DATA = "TRAVEL_ACTIVITY_DATA"
    CONTRACTUAL_AOG_FOOD_ORDERING_DATA = "CONTRACTUAL_AOG_FOOD_ORDERING_DATA"
    CONTRACTUAL_YETI_DATA = "CONTRACTUAL_YETI_DATA"
    CONTRACTUAL_BBC_PROVIDER_METADATA = "CONTRACTUAL_BBC_PROVIDER_METADATA"
    JANATA_USER_GENERATED_DATA = "JANATA_USER_GENERATED_DATA"
    TRIANGULATION_LOSERS_FOR_REFX = "TRIANGULATION_LOSERS_FOR_REFX"
    CONTRACTUAL_PRERELEASE_YT_SHOWS = "CONTRACTUAL_PRERELEASE_YT_SHOWS"
    SPII_LOSERS_FOR_REFX = "SPII_LOSERS_FOR_REFX"
    SHOPPING_PRODUCT_IMAGE = "SHOPPING_PRODUCT_IMAGE"
    SHOPPING_PRODUCT_DESCRIPTION = "SHOPPING_PRODUCT_DESCRIPTION"
    SHOPPING_PRODUCT_ATTRIBUTE = "SHOPPING_PRODUCT_ATTRIBUTE"
    SHOPPING_ON_DOT_COM_ONLY = "SHOPPING_ON_DOT_COM_ONLY"
    SHOPPING_ORGANIC_ONLY = "SHOPPING_ORGANIC_ONLY"
    SHOPPING_ORGANIC_ON_DOT_COM_ONLY = "SHOPPING_ORGANIC_ON_DOT_COM_ONLY"
    SHOPPING_PRE_RELEASE_PRODUCT = "SHOPPING_PRE_RELEASE_PRODUCT"
    SHOPPING_DO_NOT_PUBLISH_TO_TOPIC_SERVER = "SHOPPING_DO_NOT_PUBLISH_TO_TOPIC_SERVER"
    LMS_POLICY_ACKED_ONLY = "LMS_POLICY_ACKED_ONLY"
    MINED_PEOPLE = "MINED_PEOPLE"
    LIMITED_FOR_SEMANTIC_UNDERSTANDING = "LIMITED_FOR_SEMANTIC_UNDERSTANDING"
    ISOLATION_S3MEDIA_ACTION = "ISOLATION_S3_MEDIA_ACTION"
    ISOLATION_S3REAL_ESTATE = "ISOLATION_S3_REAL_ESTATE"
    ISOLATION_S3AUTOS = "ISOLATION_S3_AUTOS"
    ISOLATION_S3NLWEB = "ISOLATION_S3_NLWEB"
    ISOLATION_S3RECOMEDIA = "ISOLATION_S3_RECOMEDIA"
    ISOLATION_S3GEO_CARS = "ISOLATION_S3_GEO_CARS"
    ISOLATION_YOUTUBE_OTT = "ISOLATION_YOUTUBE_OTT"
    ISOLATION_YOUTUBE_MUSIC_BASS_ENTITIES = "ISOLATION_YOUTUBE_MUSIC_BASS_ENTITIES"
    ISOLATION_FINANCIAL_DATA = "ISOLATION_FINANCIAL_DATA"
    ISOLATION_MEDICAL = "ISOLATION_MEDICAL"
    ISOLATION_G4C = "ISOLATION_G4C"
    ISOLATION_EXPERIMENT_ONLY = "ISOLATION_EXPERIMENT_ONLY"
    ISOLATION_KE_INTERNAL = "ISOLATION_KE_INTERNAL"
    ISOLATION_WEB_CHANNELS = "ISOLATION_WEB_CHANNELS"
    ISOLATION_ONRAMP_DICTIONARY_EXPERIMENT = "ISOLATION_ONRAMP_DICTIONARY_EXPERIMENT"
    ISOLATION_S3TRAVEL_HOTEL_ROOMS = "ISOLATION_S3_TRAVEL_HOTEL_ROOMS"
    ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_IN = "ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_IN"
    ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_OUT = "ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_OUT"
    ISOLATION_PKG_APP_NAMES = "ISOLATION_PKG_APP_NAMES"
    ISOLATION_PKG_ASSISTANT_CONTACT_AFFINITY_WITH_METADATA = "ISOLATION_PKG_ASSISTANT_CONTACT_AFFINITY_WITH_METADATA"
    ISOLATION_PKG_ASSISTANT_DEVICE_SETTINGS = "ISOLATION_PKG_ASSISTANT_DEVICE_SETTINGS"
    ISOLATION_PKG_ASSISTANT_LIST_NAMES_FOR_SPEECH_BIASING = "ISOLATION_PKG_ASSISTANT_LIST_NAMES_FOR_SPEECH_BIASING"
    ISOLATION_PKG_ASSISTANT_SETTINGS_FOOTPRINTS = "ISOLATION_PKG_ASSISTANT_SETTINGS_FOOTPRINTS"
    ISOLATION_PKG_ASSISTANT_SETTINGS_NICKNAME = "ISOLATION_PKG_ASSISTANT_SETTINGS_NICKNAME"
    ISOLATION_PKG_CALENDAR_EVENTS_FOR_QUERY_ANNOTATION = "ISOLATION_PKG_CALENDAR_EVENTS_FOR_QUERY_ANNOTATION"
    ISOLATION_PKG_CALENDAR_EVENTS_FOR_SPEECH_BIASING = "ISOLATION_PKG_CALENDAR_EVENTS_FOR_SPEECH_BIASING"
    ISOLATION_PKG_CALENDARS_FOR_QUERY_ANNOTATION = "ISOLATION_PKG_CALENDARS_FOR_QUERY_ANNOTATION"
    ISOLATION_PKG_CALENDARS_FOR_SPEECH_BIASING = "ISOLATION_PKG_CALENDARS_FOR_SPEECH_BIASING"
    ISOLATION_PKG_ASSISTANT_SETTINGS_DEVICE_SETTINGS = "ISOLATION_PKG_ASSISTANT_SETTINGS_DEVICE_SETTINGS"
    PKG_ASSISTANT_CONTACT_AFFINITY_FOOTPRINTS = "PKG_ASSISTANT_CONTACT_AFFINITY_FOOTPRINTS"
    ISOLATION_PKG_CONTACT_AGGREGATED_SIGNALS = "ISOLATION_PKG_CONTACT_AGGREGATED_SIGNALS"
    ISOLATION_PKG_CONTENT_INTERESTS = "ISOLATION_PKG_CONTENT_INTERESTS"
    ISOLATION_PKG_DEVICE_INSTALLED_APPS = "ISOLATION_PKG_DEVICE_INSTALLED_APPS"
    ISOLATION_PKG_DISCOVER_SMART_HOME_DEVICES = "ISOLATION_PKG_DISCOVER_SMART_HOME_DEVICES"
    ISOLATION_PKG_DYNAMIC_ENTITIES = "ISOLATION_PKG_DYNAMIC_ENTITIES"
    ISOLATION_PKG_FLIGHT_LEG_RESERVATIONS = "ISOLATION_PKG_FLIGHT_LEG_RESERVATIONS"
    ISOLATION_PKG_FOCUS_OWNER_PROFILE = "ISOLATION_PKG_FOCUS_OWNER_PROFILE"
    ISOLATION_PKG_FORMATTED_ADDRESS = "ISOLATION_PKG_FORMATTED_ADDRESS"
    ISOLATION_PKG_GAIA = "ISOLATION_PKG_GAIA"
    ISOLATION_PKG_GELLER_ANSWERS = "ISOLATION_PKG_GELLER_ANSWERS"
    ISOLATION_PKG_ASSISTANT_EPHEMERAL_SUGGESTIONS = "ISOLATION_PKG_ASSISTANT_EPHEMERAL_SUGGESTIONS"
    ISOLATION_PKG_GMAIL_BILLS = "ISOLATION_PKG_GMAIL_BILLS"
    ISOLATION_PKG_GMAIL_ORDERS = "ISOLATION_PKG_GMAIL_ORDERS"
    ISOLATION_PKG_HABITS = "ISOLATION_PKG_HABITS"
    ISOLATION_PKG_HANDBAG_ENTITIES = "ISOLATION_PKG_HANDBAG_ENTITIES"
    ISOLATION_PKG_HERON_INTENTS_AND_TYPES = "ISOLATION_PKG_HERON_INTENTS_AND_TYPES"
    ISOLATION_PKG_HOTEL_RESERVATIONS = "ISOLATION_PKG_HOTEL_RESERVATIONS"
    ISOLATION_PKG_HOUSEHOLD = "ISOLATION_PKG_HOUSEHOLD"
    ISOLATION_PKG_LAMS_PREFERENCES = "ISOLATION_PKG_LAMS_PREFERENCES"
    ISOLATION_PKG_LOCATION_SHARING_CONTACTS = "ISOLATION_PKG_LOCATION_SHARING_CONTACTS"
    ISOLATION_PKG_MAPS_ALIAS_FOOTPRINTS = "ISOLATION_PKG_MAPS_ALIAS_FOOTPRINTS"
    ISOLATION_PKG_MAPS_SEARCH_LOCATIONS = "ISOLATION_PKG_MAPS_SEARCH_LOCATIONS"
    ISOLATION_PKG_LOCAL_LEAF_PAGE_VIEW_LOCATIONS = "ISOLATION_PKG_LOCAL_LEAF_PAGE_VIEW_LOCATIONS"
    ISOLATION_PKG_MEDIA_HABITUAL_CACHE = "ISOLATION_PKG_MEDIA_HABITUAL_CACHE"
    ISOLATION_PKG_MEDIA_LIBRARY = "ISOLATION_PKG_MEDIA_LIBRARY"
    ISOLATION_PKG_MEDIA_USER_CONTEXT_INFO = "ISOLATION_PKG_MEDIA_USER_CONTEXT_INFO"
    ISOLATION_PKG_MEDIA_USER_ENTITIES = "ISOLATION_PKG_MEDIA_USER_ENTITIES"
    ISOLATION_PKG_PARKING_LOCATIONS = "ISOLATION_PKG_PARKING_LOCATIONS"
    ISOLATION_PKG_PEOPLE_API = "ISOLATION_PKG_PEOPLE_API"
    ISOLATION_PKG_PEOPLE_API_CONTACT_ANNOTATIONS = "ISOLATION_PKG_PEOPLE_API_CONTACT_ANNOTATIONS"
    ISOLATION_PKG_PEOPLE_API_GET_PEOPLE_BY_IDS = "ISOLATION_PKG_PEOPLE_API_GET_PEOPLE_BY_IDS"
    ISOLATION_PKG_PERSONAL_CONTACT_ANNOTATIONS = "ISOLATION_PKG_PERSONAL_CONTACT_ANNOTATIONS"
    ISOLATION_PKG_PERSONAL_PLACES = "ISOLATION_PKG_PERSONAL_PLACES"
    ISOLATION_PKG_PERSONAL_SHARED_CONTACT_ANNOTATIONS = "ISOLATION_PKG_PERSONAL_SHARED_CONTACT_ANNOTATIONS"
    ISOLATION_PKG_PERSONALIZED_PRONUNCIATIONS = "ISOLATION_PKG_PERSONALIZED_PRONUNCIATIONS"
    ISOLATION_PKG_PLAY_AUDIO_BOOKS = "ISOLATION_PKG_PLAY_AUDIO_BOOKS"
    ISOLATION_PKG_PWS_ASSISTANT_CONTACTS_FOOTPRINTS = "ISOLATION_PKG_PWS_ASSISTANT_CONTACTS_FOOTPRINTS"
    ISOLATION_PKG_ASSISTANT_UPP_PERSONAL_TOP_ENTITIES = "ISOLATION_PKG_ASSISTANT_UPP_PERSONAL_TOP_ENTITIES"
    PKG_RESERVATION_DATA = "PKG_RESERVATION_DATA"
    ISOLATION_PKG_GI_HOTEL_RESERVATION_DATA = "ISOLATION_PKG_GI_HOTEL_RESERVATION_DATA"
    ISOLATION_PKG_GI_FLIGHT_RESERVATION_DATA = "ISOLATION_PKG_GI_FLIGHT_RESERVATION_DATA"
    ISOLATION_PKG_GI_CAR_RENTAL_RESERVATION_DATA = "ISOLATION_PKG_GI_CAR_RENTAL_RESERVATION_DATA"
    ISOLATION_PKG_GI_TRANSPORTATION_RESERVATION_DATA = "ISOLATION_PKG_GI_TRANSPORTATION_RESERVATION_DATA"
    ISOLATION_PKG_GI_RESTAURANT_RESERVATION_DATA = "ISOLATION_PKG_GI_RESTAURANT_RESERVATION_DATA"
    ISOLATION_PKG_RESTAURANT_RESERVATIONS = "ISOLATION_PKG_RESTAURANT_RESERVATIONS"
    ISOLATION_PKG_SELF_ENTITIES = "ISOLATION_PKG_SELF_ENTITIES"
    ISOLATION_PKG_SOCIAL_EVENT_RESERVATIONS = "ISOLATION_PKG_SOCIAL_EVENT_RESERVATIONS"
    ISOLATION_PKG_SOCIAL_GRAPH_PEOPLE_API = "ISOLATION_PKG_SOCIAL_GRAPH_PEOPLE_API"
    ISOLATION_PKG_STADIA_CONTACTS = "ISOLATION_PKG_STADIA_CONTACTS"
    ISOLATION_PKG_STARLIGHT_BULK_LOOKUP = "ISOLATION_PKG_STARLIGHT_BULK_LOOKUP"
    ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT = "ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT"
    ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT_CONTACTS = "ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT_CONTACTS"
    ISOLATION_PKG_STARLIGHT_COMPOSITE = "ISOLATION_PKG_STARLIGHT_COMPOSITE"
    ISOLATION_PKG_STARLIGHT_COMPOSITE_FACE_LABELS = "ISOLATION_PKG_STARLIGHT_COMPOSITE_FACE_LABELS"
    ISOLATION_PKG_STARLIGHT_FACE_LABELS = "ISOLATION_PKG_STARLIGHT_FACE_LABELS"
    ISOLATION_PKG_STARLIGHT_QUERY = "ISOLATION_PKG_STARLIGHT_QUERY"
    ISOLATION_PKG_STARLIGHT_TOP_CONTACTS = "ISOLATION_PKG_STARLIGHT_TOP_CONTACTS"
    ISOLATION_PKG_STARLIGHT_VISIBLE_TO_GUESTS = "ISOLATION_PKG_STARLIGHT_VISIBLE_TO_GUESTS"
    ISOLATION_PKG_STRUCTURED_MEMORY_FOOTPRINTS = "ISOLATION_PKG_STRUCTURED_MEMORY_FOOTPRINTS"
    ISOLATION_PKG_TEACH_AND_LEARN_ENTITIES = "ISOLATION_PKG_TEACH_AND_LEARN_ENTITIES"
    ISOLATION_PKG_TYPED_QUERIES = "ISOLATION_PKG_TYPED_QUERIES"
    ISOLATION_PKG_ASSISTANT_ROUTINES = "ISOLATION_PKG_ASSISTANT_ROUTINES"
    ISOLATION_PKG_VANITY_COLLECTIONS = "ISOLATION_PKG_VANITY_COLLECTIONS"
    ISOLATION_PKG_WEBSEARCH = "ISOLATION_PKG_WEBSEARCH"
    ISOLATION_PKG_WHITEPAGES_PHONE_NUMBER = "ISOLATION_PKG_WHITEPAGES_PHONE_NUMBER"
    ISOLATION_PKG_VOICE_PROFILE = "ISOLATION_PKG_VOICE_PROFILE"
    ISOLATION_PKG_YOUTUBE_ASSISTANT_CONTEXT = "ISOLATION_PKG_YOUTUBE_ASSISTANT_CONTEXT"
    ISOLATION_PKG_YOUTUBE_ASSISTANT_XWALKSAFE_CONTEXT = "ISOLATION_PKG_YOUTUBE_ASSISTANT_XWALKSAFE_CONTEXT"
    ISOLATION_PKG_YOUTUBE_MUSIC_LOCKER = "ISOLATION_PKG_YOUTUBE_MUSIC_LOCKER"
    ISOLATION_PKG_YOUTUBE_PLAYLISTS = "ISOLATION_PKG_YOUTUBE_PLAYLISTS"
    ISOLATION_PKG_YOUTUBE_PLAYLIST_SEARCH = "ISOLATION_PKG_YOUTUBE_PLAYLIST_SEARCH"
    ISOLATION_PKG_YOUTUBE_PRIVATE_PLAYLISTS = "ISOLATION_PKG_YOUTUBE_PRIVATE_PLAYLISTS"
    ISOLATION_PKG_YOUTUBE_PUBLIC_AND_PRIVATE_PLAYLISTS = "ISOLATION_PKG_YOUTUBE_PUBLIC_AND_PRIVATE_PLAYLISTS"
    ISOLATION_S3CREATOR_PRESENCE = "ISOLATION_S3_CREATOR_PRESENCE"
    ISOLATION_S12Y_RECIPE_INGREDIENT_INSIGHTS = "ISOLATION_S12Y_RECIPE_INGREDIENT_INSIGHTS"
    ISOLATION_SCOUTS_SOCIETAL_CONTEXT_ENTITIES = "ISOLATION_SCOUTS_SOCIETAL_CONTEXT_ENTITIES"
    ISOLATION_ASTROLOGY_HOROSCOPE = "ISOLATION_ASTROLOGY_HOROSCOPE"
    ISOLATION_LLM_GENERATED_TVM_SYNOPSIS = "ISOLATION_LLM_GENERATED_TVM_SYNOPSIS"
    ISOLATION_GENERATED_DATA = "ISOLATION_GENERATED_DATA"
    UMP_TESTING_ONLY = "UMP_TESTING_ONLY"
    INTENTJOINS_NB_SIGNALS = "INTENTJOINS_NB_SIGNALS"
    ADS_INTEGRITY_ANNOTATION = "ADS_INTEGRITY_ANNOTATION"
    COVID_MAPS_SENSITIVE = "COVID_MAPS_SENSITIVE"
    KE_TRUST = "KE_TRUST"
    SENSITIVE_ENTITIES_CLASSIFICATION = "SENSITIVE_ENTITIES_CLASSIFICATION"
    ISOLATION_S3DATASEARCH = "ISOLATION_S3_DATASEARCH"
    VIRTUALCARE_US = "VIRTUALCARE_US"
    NETFLIX_AVAILABILITY_MEDIA_ACTION = "NETFLIX_AVAILABILITY_MEDIA_ACTION"
    ACCC_RISKY_DATA = "ACCC_RISKY_DATA"
    AU_ACCC_RISKY_FOR_DISPLAY = "AU_ACCC_RISKY_FOR_DISPLAY"
    GEO_FEATURE_RESTRICTION = "GEO_FEATURE_RESTRICTION"
    RIGHTS_MANAGEMENT100 = "RIGHTS_MANAGEMENT_100"
    RIGHTS_MANAGEMENT101 = "RIGHTS_MANAGEMENT_101"
    RIGHTS_MANAGEMENT102 = "RIGHTS_MANAGEMENT_102"
    RIGHTS_MANAGEMENT_INSIDER_RISK = "RIGHTS_MANAGEMENT_INSIDER_RISK"
    RIGHTS_MANAGEMENT_EBF_DATA = "RIGHTS_MANAGEMENT_EBF_DATA"
    DICTIONARY_DATA_OXFORD = "DICTIONARY_DATA_OXFORD"
    DICTIONARY_DATA_LE_ROBERT = "DICTIONARY_DATA_LE_ROBERT"
    ENTITY_TEXT_FEATURES = "ENTITY_TEXT_FEATURES"
    AR_ONBOARDING_TEST = "AR_ONBOARDING_TEST"
    AR_ONBOARDING_TEST2 = "AR_ONBOARDING_TEST_2"
    MATERIALIZED_ENRICHER_INTERNAL = "MATERIALIZED_ENRICHER_INTERNAL"
    MATERIALIZED_SCUBED_INTERNAL = "MATERIALIZED_SCUBED_INTERNAL"

    def visit(
        self,
        access_requirement_unspecified: typing.Callable[[], T_Result],
        legacy_restriction: typing.Callable[[], T_Result],
        legal_unservable_until_further_review: typing.Callable[[], T_Result],
        contractual_prerelease_music_data: typing.Callable[[], T_Result],
        contractual_prerelease_music_data_gpm: typing.Callable[[], T_Result],
        contractual_stats_llc_data: typing.Callable[[], T_Result],
        legal_public_domain_us: typing.Callable[[], T_Result],
        legal_geo_not_servable_in_china: typing.Callable[[], T_Result],
        access_requirement_out_of_range: typing.Callable[[], T_Result],
        spii_search_public_interest: typing.Callable[[], T_Result],
        spii_kgo: typing.Callable[[], T_Result],
        spii_waldref: typing.Callable[[], T_Result],
        contractual_opta_data_migration: typing.Callable[[], T_Result],
        contractual_stats_data_migration: typing.Callable[[], T_Result],
        technical_debt_sirius_migration: typing.Callable[[], T_Result],
        technical_in_development_geo_kg_ugc: typing.Callable[[], T_Result],
        moma_restricted_tvc: typing.Callable[[], T_Result],
        moma_unrestricted_tvc: typing.Callable[[], T_Result],
        moma_fte: typing.Callable[[], T_Result],
        aog_test_data: typing.Callable[[], T_Result],
        contractual_netflix_data: typing.Callable[[], T_Result],
        contractual_netflix_gracenote: typing.Callable[[], T_Result],
        contractual_spotify_podcast_data: typing.Callable[[], T_Result],
        contractual_ipg_data: typing.Callable[[], T_Result],
        contractual_youview_data: typing.Callable[[], T_Result],
        contractual_youtube_alc_data: typing.Callable[[], T_Result],
        creator_presence_data: typing.Callable[[], T_Result],
        youtube_podcasts_data: typing.Callable[[], T_Result],
        technical_unreconciled_media_action: typing.Callable[[], T_Result],
        contractual_audible_data: typing.Callable[[], T_Result],
        contractual_search_netflix_data: typing.Callable[[], T_Result],
        contractual_assistant_media_actions: typing.Callable[[], T_Result],
        contractual_android_tv_netflix_data: typing.Callable[[], T_Result],
        contractual_google_play_movies_data: typing.Callable[[], T_Result],
        contractual_ranking_provider_popularity_data: typing.Callable[[], T_Result],
        contractual_carbon_index_data: typing.Callable[[], T_Result],
        contractual_carbon_index_app: typing.Callable[[], T_Result],
        travel_activity_data: typing.Callable[[], T_Result],
        contractual_aog_food_ordering_data: typing.Callable[[], T_Result],
        contractual_yeti_data: typing.Callable[[], T_Result],
        contractual_bbc_provider_metadata: typing.Callable[[], T_Result],
        janata_user_generated_data: typing.Callable[[], T_Result],
        triangulation_losers_for_refx: typing.Callable[[], T_Result],
        contractual_prerelease_yt_shows: typing.Callable[[], T_Result],
        spii_losers_for_refx: typing.Callable[[], T_Result],
        shopping_product_image: typing.Callable[[], T_Result],
        shopping_product_description: typing.Callable[[], T_Result],
        shopping_product_attribute: typing.Callable[[], T_Result],
        shopping_on_dot_com_only: typing.Callable[[], T_Result],
        shopping_organic_only: typing.Callable[[], T_Result],
        shopping_organic_on_dot_com_only: typing.Callable[[], T_Result],
        shopping_pre_release_product: typing.Callable[[], T_Result],
        shopping_do_not_publish_to_topic_server: typing.Callable[[], T_Result],
        lms_policy_acked_only: typing.Callable[[], T_Result],
        mined_people: typing.Callable[[], T_Result],
        limited_for_semantic_understanding: typing.Callable[[], T_Result],
        isolation_s3media_action: typing.Callable[[], T_Result],
        isolation_s3real_estate: typing.Callable[[], T_Result],
        isolation_s3autos: typing.Callable[[], T_Result],
        isolation_s3nlweb: typing.Callable[[], T_Result],
        isolation_s3recomedia: typing.Callable[[], T_Result],
        isolation_s3geo_cars: typing.Callable[[], T_Result],
        isolation_youtube_ott: typing.Callable[[], T_Result],
        isolation_youtube_music_bass_entities: typing.Callable[[], T_Result],
        isolation_financial_data: typing.Callable[[], T_Result],
        isolation_medical: typing.Callable[[], T_Result],
        isolation_g4c: typing.Callable[[], T_Result],
        isolation_experiment_only: typing.Callable[[], T_Result],
        isolation_ke_internal: typing.Callable[[], T_Result],
        isolation_web_channels: typing.Callable[[], T_Result],
        isolation_onramp_dictionary_experiment: typing.Callable[[], T_Result],
        isolation_s3travel_hotel_rooms: typing.Callable[[], T_Result],
        isolation_pkg_android_auto_embedded_signed_in: typing.Callable[[], T_Result],
        isolation_pkg_android_auto_embedded_signed_out: typing.Callable[[], T_Result],
        isolation_pkg_app_names: typing.Callable[[], T_Result],
        isolation_pkg_assistant_contact_affinity_with_metadata: typing.Callable[[], T_Result],
        isolation_pkg_assistant_device_settings: typing.Callable[[], T_Result],
        isolation_pkg_assistant_list_names_for_speech_biasing: typing.Callable[[], T_Result],
        isolation_pkg_assistant_settings_footprints: typing.Callable[[], T_Result],
        isolation_pkg_assistant_settings_nickname: typing.Callable[[], T_Result],
        isolation_pkg_calendar_events_for_query_annotation: typing.Callable[[], T_Result],
        isolation_pkg_calendar_events_for_speech_biasing: typing.Callable[[], T_Result],
        isolation_pkg_calendars_for_query_annotation: typing.Callable[[], T_Result],
        isolation_pkg_calendars_for_speech_biasing: typing.Callable[[], T_Result],
        isolation_pkg_assistant_settings_device_settings: typing.Callable[[], T_Result],
        pkg_assistant_contact_affinity_footprints: typing.Callable[[], T_Result],
        isolation_pkg_contact_aggregated_signals: typing.Callable[[], T_Result],
        isolation_pkg_content_interests: typing.Callable[[], T_Result],
        isolation_pkg_device_installed_apps: typing.Callable[[], T_Result],
        isolation_pkg_discover_smart_home_devices: typing.Callable[[], T_Result],
        isolation_pkg_dynamic_entities: typing.Callable[[], T_Result],
        isolation_pkg_flight_leg_reservations: typing.Callable[[], T_Result],
        isolation_pkg_focus_owner_profile: typing.Callable[[], T_Result],
        isolation_pkg_formatted_address: typing.Callable[[], T_Result],
        isolation_pkg_gaia: typing.Callable[[], T_Result],
        isolation_pkg_geller_answers: typing.Callable[[], T_Result],
        isolation_pkg_assistant_ephemeral_suggestions: typing.Callable[[], T_Result],
        isolation_pkg_gmail_bills: typing.Callable[[], T_Result],
        isolation_pkg_gmail_orders: typing.Callable[[], T_Result],
        isolation_pkg_habits: typing.Callable[[], T_Result],
        isolation_pkg_handbag_entities: typing.Callable[[], T_Result],
        isolation_pkg_heron_intents_and_types: typing.Callable[[], T_Result],
        isolation_pkg_hotel_reservations: typing.Callable[[], T_Result],
        isolation_pkg_household: typing.Callable[[], T_Result],
        isolation_pkg_lams_preferences: typing.Callable[[], T_Result],
        isolation_pkg_location_sharing_contacts: typing.Callable[[], T_Result],
        isolation_pkg_maps_alias_footprints: typing.Callable[[], T_Result],
        isolation_pkg_maps_search_locations: typing.Callable[[], T_Result],
        isolation_pkg_local_leaf_page_view_locations: typing.Callable[[], T_Result],
        isolation_pkg_media_habitual_cache: typing.Callable[[], T_Result],
        isolation_pkg_media_library: typing.Callable[[], T_Result],
        isolation_pkg_media_user_context_info: typing.Callable[[], T_Result],
        isolation_pkg_media_user_entities: typing.Callable[[], T_Result],
        isolation_pkg_parking_locations: typing.Callable[[], T_Result],
        isolation_pkg_people_api: typing.Callable[[], T_Result],
        isolation_pkg_people_api_contact_annotations: typing.Callable[[], T_Result],
        isolation_pkg_people_api_get_people_by_ids: typing.Callable[[], T_Result],
        isolation_pkg_personal_contact_annotations: typing.Callable[[], T_Result],
        isolation_pkg_personal_places: typing.Callable[[], T_Result],
        isolation_pkg_personal_shared_contact_annotations: typing.Callable[[], T_Result],
        isolation_pkg_personalized_pronunciations: typing.Callable[[], T_Result],
        isolation_pkg_play_audio_books: typing.Callable[[], T_Result],
        isolation_pkg_pws_assistant_contacts_footprints: typing.Callable[[], T_Result],
        isolation_pkg_assistant_upp_personal_top_entities: typing.Callable[[], T_Result],
        pkg_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_gi_hotel_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_gi_flight_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_gi_car_rental_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_gi_transportation_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_gi_restaurant_reservation_data: typing.Callable[[], T_Result],
        isolation_pkg_restaurant_reservations: typing.Callable[[], T_Result],
        isolation_pkg_self_entities: typing.Callable[[], T_Result],
        isolation_pkg_social_event_reservations: typing.Callable[[], T_Result],
        isolation_pkg_social_graph_people_api: typing.Callable[[], T_Result],
        isolation_pkg_stadia_contacts: typing.Callable[[], T_Result],
        isolation_pkg_starlight_bulk_lookup: typing.Callable[[], T_Result],
        isolation_pkg_starlight_bulk_lookup_consistent: typing.Callable[[], T_Result],
        isolation_pkg_starlight_bulk_lookup_consistent_contacts: typing.Callable[[], T_Result],
        isolation_pkg_starlight_composite: typing.Callable[[], T_Result],
        isolation_pkg_starlight_composite_face_labels: typing.Callable[[], T_Result],
        isolation_pkg_starlight_face_labels: typing.Callable[[], T_Result],
        isolation_pkg_starlight_query: typing.Callable[[], T_Result],
        isolation_pkg_starlight_top_contacts: typing.Callable[[], T_Result],
        isolation_pkg_starlight_visible_to_guests: typing.Callable[[], T_Result],
        isolation_pkg_structured_memory_footprints: typing.Callable[[], T_Result],
        isolation_pkg_teach_and_learn_entities: typing.Callable[[], T_Result],
        isolation_pkg_typed_queries: typing.Callable[[], T_Result],
        isolation_pkg_assistant_routines: typing.Callable[[], T_Result],
        isolation_pkg_vanity_collections: typing.Callable[[], T_Result],
        isolation_pkg_websearch: typing.Callable[[], T_Result],
        isolation_pkg_whitepages_phone_number: typing.Callable[[], T_Result],
        isolation_pkg_voice_profile: typing.Callable[[], T_Result],
        isolation_pkg_youtube_assistant_context: typing.Callable[[], T_Result],
        isolation_pkg_youtube_assistant_xwalksafe_context: typing.Callable[[], T_Result],
        isolation_pkg_youtube_music_locker: typing.Callable[[], T_Result],
        isolation_pkg_youtube_playlists: typing.Callable[[], T_Result],
        isolation_pkg_youtube_playlist_search: typing.Callable[[], T_Result],
        isolation_pkg_youtube_private_playlists: typing.Callable[[], T_Result],
        isolation_pkg_youtube_public_and_private_playlists: typing.Callable[[], T_Result],
        isolation_s3creator_presence: typing.Callable[[], T_Result],
        isolation_s12y_recipe_ingredient_insights: typing.Callable[[], T_Result],
        isolation_scouts_societal_context_entities: typing.Callable[[], T_Result],
        isolation_astrology_horoscope: typing.Callable[[], T_Result],
        isolation_llm_generated_tvm_synopsis: typing.Callable[[], T_Result],
        isolation_generated_data: typing.Callable[[], T_Result],
        ump_testing_only: typing.Callable[[], T_Result],
        intentjoins_nb_signals: typing.Callable[[], T_Result],
        ads_integrity_annotation: typing.Callable[[], T_Result],
        covid_maps_sensitive: typing.Callable[[], T_Result],
        ke_trust: typing.Callable[[], T_Result],
        sensitive_entities_classification: typing.Callable[[], T_Result],
        isolation_s3datasearch: typing.Callable[[], T_Result],
        virtualcare_us: typing.Callable[[], T_Result],
        netflix_availability_media_action: typing.Callable[[], T_Result],
        accc_risky_data: typing.Callable[[], T_Result],
        au_accc_risky_for_display: typing.Callable[[], T_Result],
        geo_feature_restriction: typing.Callable[[], T_Result],
        rights_management100: typing.Callable[[], T_Result],
        rights_management101: typing.Callable[[], T_Result],
        rights_management102: typing.Callable[[], T_Result],
        rights_management_insider_risk: typing.Callable[[], T_Result],
        rights_management_ebf_data: typing.Callable[[], T_Result],
        dictionary_data_oxford: typing.Callable[[], T_Result],
        dictionary_data_le_robert: typing.Callable[[], T_Result],
        entity_text_features: typing.Callable[[], T_Result],
        ar_onboarding_test: typing.Callable[[], T_Result],
        ar_onboarding_test2: typing.Callable[[], T_Result],
        materialized_enricher_internal: typing.Callable[[], T_Result],
        materialized_scubed_internal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ACCESS_REQUIREMENT_UNSPECIFIED:
            return access_requirement_unspecified()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LEGACY_RESTRICTION:
            return legacy_restriction()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LEGAL_UNSERVABLE_UNTIL_FURTHER_REVIEW:
            return legal_unservable_until_further_review()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_PRERELEASE_MUSIC_DATA:
            return contractual_prerelease_music_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_PRERELEASE_MUSIC_DATA_GPM:
            return contractual_prerelease_music_data_gpm()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_STATS_LLC_DATA:
            return contractual_stats_llc_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LEGAL_PUBLIC_DOMAIN_US:
            return legal_public_domain_us()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LEGAL_GEO_NOT_SERVABLE_IN_CHINA:
            return legal_geo_not_servable_in_china()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ACCESS_REQUIREMENT_OUT_OF_RANGE:
            return access_requirement_out_of_range()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SPII_SEARCH_PUBLIC_INTEREST:
            return spii_search_public_interest()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SPII_KGO:
            return spii_kgo()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SPII_WALDREF:
            return spii_waldref()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_OPTA_DATA_MIGRATION:
            return contractual_opta_data_migration()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_STATS_DATA_MIGRATION:
            return contractual_stats_data_migration()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.TECHNICAL_DEBT_SIRIUS_MIGRATION:
            return technical_debt_sirius_migration()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.TECHNICAL_IN_DEVELOPMENT_GEO_KG_UGC:
            return technical_in_development_geo_kg_ugc()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MOMA_RESTRICTED_TVC:
            return moma_restricted_tvc()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MOMA_UNRESTRICTED_TVC:
            return moma_unrestricted_tvc()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MOMA_FTE:
            return moma_fte()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.AOG_TEST_DATA:
            return aog_test_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_NETFLIX_DATA:
            return contractual_netflix_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_NETFLIX_GRACENOTE:
            return contractual_netflix_gracenote()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_SPOTIFY_PODCAST_DATA:
            return contractual_spotify_podcast_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_IPG_DATA:
            return contractual_ipg_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_YOUVIEW_DATA:
            return contractual_youview_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_YOUTUBE_ALC_DATA:
            return contractual_youtube_alc_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CREATOR_PRESENCE_DATA:
            return creator_presence_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.YOUTUBE_PODCASTS_DATA:
            return youtube_podcasts_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.TECHNICAL_UNRECONCILED_MEDIA_ACTION:
            return technical_unreconciled_media_action()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_AUDIBLE_DATA:
            return contractual_audible_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_SEARCH_NETFLIX_DATA:
            return contractual_search_netflix_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_ASSISTANT_MEDIA_ACTIONS:
            return contractual_assistant_media_actions()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_ANDROID_TV_NETFLIX_DATA:
            return contractual_android_tv_netflix_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_GOOGLE_PLAY_MOVIES_DATA:
            return contractual_google_play_movies_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_RANKING_PROVIDER_POPULARITY_DATA:
            return contractual_ranking_provider_popularity_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_CARBON_INDEX_DATA:
            return contractual_carbon_index_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_CARBON_INDEX_APP:
            return contractual_carbon_index_app()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.TRAVEL_ACTIVITY_DATA:
            return travel_activity_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_AOG_FOOD_ORDERING_DATA:
            return contractual_aog_food_ordering_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_YETI_DATA:
            return contractual_yeti_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_BBC_PROVIDER_METADATA:
            return contractual_bbc_provider_metadata()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.JANATA_USER_GENERATED_DATA:
            return janata_user_generated_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.TRIANGULATION_LOSERS_FOR_REFX:
            return triangulation_losers_for_refx()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.CONTRACTUAL_PRERELEASE_YT_SHOWS:
            return contractual_prerelease_yt_shows()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SPII_LOSERS_FOR_REFX:
            return spii_losers_for_refx()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_PRODUCT_IMAGE:
            return shopping_product_image()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_PRODUCT_DESCRIPTION:
            return shopping_product_description()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_PRODUCT_ATTRIBUTE:
            return shopping_product_attribute()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_ON_DOT_COM_ONLY:
            return shopping_on_dot_com_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_ORGANIC_ONLY:
            return shopping_organic_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_ORGANIC_ON_DOT_COM_ONLY:
            return shopping_organic_on_dot_com_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_PRE_RELEASE_PRODUCT:
            return shopping_pre_release_product()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SHOPPING_DO_NOT_PUBLISH_TO_TOPIC_SERVER:
            return shopping_do_not_publish_to_topic_server()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LMS_POLICY_ACKED_ONLY:
            return lms_policy_acked_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MINED_PEOPLE:
            return mined_people()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.LIMITED_FOR_SEMANTIC_UNDERSTANDING:
            return limited_for_semantic_understanding()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3MEDIA_ACTION:
            return isolation_s3media_action()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3REAL_ESTATE:
            return isolation_s3real_estate()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3AUTOS:
            return isolation_s3autos()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3NLWEB:
            return isolation_s3nlweb()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3RECOMEDIA:
            return isolation_s3recomedia()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3GEO_CARS:
            return isolation_s3geo_cars()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_YOUTUBE_OTT:
            return isolation_youtube_ott()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_YOUTUBE_MUSIC_BASS_ENTITIES:
            return isolation_youtube_music_bass_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_FINANCIAL_DATA:
            return isolation_financial_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_MEDICAL:
            return isolation_medical()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_G4C:
            return isolation_g4c()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_EXPERIMENT_ONLY:
            return isolation_experiment_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_KE_INTERNAL:
            return isolation_ke_internal()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_WEB_CHANNELS:
            return isolation_web_channels()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_ONRAMP_DICTIONARY_EXPERIMENT:
            return isolation_onramp_dictionary_experiment()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3TRAVEL_HOTEL_ROOMS:
            return isolation_s3travel_hotel_rooms()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_IN:
            return isolation_pkg_android_auto_embedded_signed_in()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ANDROID_AUTO_EMBEDDED_SIGNED_OUT:
            return isolation_pkg_android_auto_embedded_signed_out()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_APP_NAMES:
            return isolation_pkg_app_names()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_CONTACT_AFFINITY_WITH_METADATA:
            return isolation_pkg_assistant_contact_affinity_with_metadata()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_DEVICE_SETTINGS:
            return isolation_pkg_assistant_device_settings()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_LIST_NAMES_FOR_SPEECH_BIASING:
            return isolation_pkg_assistant_list_names_for_speech_biasing()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_SETTINGS_FOOTPRINTS:
            return isolation_pkg_assistant_settings_footprints()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_SETTINGS_NICKNAME:
            return isolation_pkg_assistant_settings_nickname()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CALENDAR_EVENTS_FOR_QUERY_ANNOTATION:
            return isolation_pkg_calendar_events_for_query_annotation()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CALENDAR_EVENTS_FOR_SPEECH_BIASING:
            return isolation_pkg_calendar_events_for_speech_biasing()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CALENDARS_FOR_QUERY_ANNOTATION:
            return isolation_pkg_calendars_for_query_annotation()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CALENDARS_FOR_SPEECH_BIASING:
            return isolation_pkg_calendars_for_speech_biasing()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_SETTINGS_DEVICE_SETTINGS:
            return isolation_pkg_assistant_settings_device_settings()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.PKG_ASSISTANT_CONTACT_AFFINITY_FOOTPRINTS:
            return pkg_assistant_contact_affinity_footprints()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CONTACT_AGGREGATED_SIGNALS:
            return isolation_pkg_contact_aggregated_signals()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_CONTENT_INTERESTS:
            return isolation_pkg_content_interests()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_DEVICE_INSTALLED_APPS:
            return isolation_pkg_device_installed_apps()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_DISCOVER_SMART_HOME_DEVICES:
            return isolation_pkg_discover_smart_home_devices()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_DYNAMIC_ENTITIES:
            return isolation_pkg_dynamic_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_FLIGHT_LEG_RESERVATIONS:
            return isolation_pkg_flight_leg_reservations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_FOCUS_OWNER_PROFILE:
            return isolation_pkg_focus_owner_profile()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_FORMATTED_ADDRESS:
            return isolation_pkg_formatted_address()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GAIA:
            return isolation_pkg_gaia()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GELLER_ANSWERS:
            return isolation_pkg_geller_answers()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_EPHEMERAL_SUGGESTIONS:
            return isolation_pkg_assistant_ephemeral_suggestions()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GMAIL_BILLS:
            return isolation_pkg_gmail_bills()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GMAIL_ORDERS:
            return isolation_pkg_gmail_orders()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_HABITS:
            return isolation_pkg_habits()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_HANDBAG_ENTITIES:
            return isolation_pkg_handbag_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_HERON_INTENTS_AND_TYPES:
            return isolation_pkg_heron_intents_and_types()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_HOTEL_RESERVATIONS:
            return isolation_pkg_hotel_reservations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_HOUSEHOLD:
            return isolation_pkg_household()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_LAMS_PREFERENCES:
            return isolation_pkg_lams_preferences()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_LOCATION_SHARING_CONTACTS:
            return isolation_pkg_location_sharing_contacts()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MAPS_ALIAS_FOOTPRINTS:
            return isolation_pkg_maps_alias_footprints()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MAPS_SEARCH_LOCATIONS:
            return isolation_pkg_maps_search_locations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_LOCAL_LEAF_PAGE_VIEW_LOCATIONS:
            return isolation_pkg_local_leaf_page_view_locations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MEDIA_HABITUAL_CACHE:
            return isolation_pkg_media_habitual_cache()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MEDIA_LIBRARY:
            return isolation_pkg_media_library()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MEDIA_USER_CONTEXT_INFO:
            return isolation_pkg_media_user_context_info()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_MEDIA_USER_ENTITIES:
            return isolation_pkg_media_user_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PARKING_LOCATIONS:
            return isolation_pkg_parking_locations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PEOPLE_API:
            return isolation_pkg_people_api()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PEOPLE_API_CONTACT_ANNOTATIONS:
            return isolation_pkg_people_api_contact_annotations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PEOPLE_API_GET_PEOPLE_BY_IDS:
            return isolation_pkg_people_api_get_people_by_ids()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PERSONAL_CONTACT_ANNOTATIONS:
            return isolation_pkg_personal_contact_annotations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PERSONAL_PLACES:
            return isolation_pkg_personal_places()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PERSONAL_SHARED_CONTACT_ANNOTATIONS:
            return isolation_pkg_personal_shared_contact_annotations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PERSONALIZED_PRONUNCIATIONS:
            return isolation_pkg_personalized_pronunciations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PLAY_AUDIO_BOOKS:
            return isolation_pkg_play_audio_books()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_PWS_ASSISTANT_CONTACTS_FOOTPRINTS:
            return isolation_pkg_pws_assistant_contacts_footprints()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_UPP_PERSONAL_TOP_ENTITIES:
            return isolation_pkg_assistant_upp_personal_top_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.PKG_RESERVATION_DATA:
            return pkg_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GI_HOTEL_RESERVATION_DATA:
            return isolation_pkg_gi_hotel_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GI_FLIGHT_RESERVATION_DATA:
            return isolation_pkg_gi_flight_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GI_CAR_RENTAL_RESERVATION_DATA:
            return isolation_pkg_gi_car_rental_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GI_TRANSPORTATION_RESERVATION_DATA:
            return isolation_pkg_gi_transportation_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_GI_RESTAURANT_RESERVATION_DATA:
            return isolation_pkg_gi_restaurant_reservation_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_RESTAURANT_RESERVATIONS:
            return isolation_pkg_restaurant_reservations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_SELF_ENTITIES:
            return isolation_pkg_self_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_SOCIAL_EVENT_RESERVATIONS:
            return isolation_pkg_social_event_reservations()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_SOCIAL_GRAPH_PEOPLE_API:
            return isolation_pkg_social_graph_people_api()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STADIA_CONTACTS:
            return isolation_pkg_stadia_contacts()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_BULK_LOOKUP:
            return isolation_pkg_starlight_bulk_lookup()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT:
            return isolation_pkg_starlight_bulk_lookup_consistent()
        if (
            self
            is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_BULK_LOOKUP_CONSISTENT_CONTACTS
        ):
            return isolation_pkg_starlight_bulk_lookup_consistent_contacts()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_COMPOSITE:
            return isolation_pkg_starlight_composite()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_COMPOSITE_FACE_LABELS:
            return isolation_pkg_starlight_composite_face_labels()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_FACE_LABELS:
            return isolation_pkg_starlight_face_labels()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_QUERY:
            return isolation_pkg_starlight_query()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_TOP_CONTACTS:
            return isolation_pkg_starlight_top_contacts()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STARLIGHT_VISIBLE_TO_GUESTS:
            return isolation_pkg_starlight_visible_to_guests()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_STRUCTURED_MEMORY_FOOTPRINTS:
            return isolation_pkg_structured_memory_footprints()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_TEACH_AND_LEARN_ENTITIES:
            return isolation_pkg_teach_and_learn_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_TYPED_QUERIES:
            return isolation_pkg_typed_queries()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_ASSISTANT_ROUTINES:
            return isolation_pkg_assistant_routines()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_VANITY_COLLECTIONS:
            return isolation_pkg_vanity_collections()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_WEBSEARCH:
            return isolation_pkg_websearch()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_WHITEPAGES_PHONE_NUMBER:
            return isolation_pkg_whitepages_phone_number()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_VOICE_PROFILE:
            return isolation_pkg_voice_profile()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_ASSISTANT_CONTEXT:
            return isolation_pkg_youtube_assistant_context()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_ASSISTANT_XWALKSAFE_CONTEXT:
            return isolation_pkg_youtube_assistant_xwalksafe_context()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_MUSIC_LOCKER:
            return isolation_pkg_youtube_music_locker()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_PLAYLISTS:
            return isolation_pkg_youtube_playlists()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_PLAYLIST_SEARCH:
            return isolation_pkg_youtube_playlist_search()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_PRIVATE_PLAYLISTS:
            return isolation_pkg_youtube_private_playlists()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_PKG_YOUTUBE_PUBLIC_AND_PRIVATE_PLAYLISTS:
            return isolation_pkg_youtube_public_and_private_playlists()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3CREATOR_PRESENCE:
            return isolation_s3creator_presence()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S12Y_RECIPE_INGREDIENT_INSIGHTS:
            return isolation_s12y_recipe_ingredient_insights()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_SCOUTS_SOCIETAL_CONTEXT_ENTITIES:
            return isolation_scouts_societal_context_entities()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_ASTROLOGY_HOROSCOPE:
            return isolation_astrology_horoscope()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_LLM_GENERATED_TVM_SYNOPSIS:
            return isolation_llm_generated_tvm_synopsis()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_GENERATED_DATA:
            return isolation_generated_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.UMP_TESTING_ONLY:
            return ump_testing_only()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.INTENTJOINS_NB_SIGNALS:
            return intentjoins_nb_signals()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ADS_INTEGRITY_ANNOTATION:
            return ads_integrity_annotation()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.COVID_MAPS_SENSITIVE:
            return covid_maps_sensitive()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.KE_TRUST:
            return ke_trust()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.SENSITIVE_ENTITIES_CLASSIFICATION:
            return sensitive_entities_classification()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ISOLATION_S3DATASEARCH:
            return isolation_s3datasearch()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.VIRTUALCARE_US:
            return virtualcare_us()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.NETFLIX_AVAILABILITY_MEDIA_ACTION:
            return netflix_availability_media_action()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ACCC_RISKY_DATA:
            return accc_risky_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.AU_ACCC_RISKY_FOR_DISPLAY:
            return au_accc_risky_for_display()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.GEO_FEATURE_RESTRICTION:
            return geo_feature_restriction()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.RIGHTS_MANAGEMENT100:
            return rights_management100()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.RIGHTS_MANAGEMENT101:
            return rights_management101()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.RIGHTS_MANAGEMENT102:
            return rights_management102()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.RIGHTS_MANAGEMENT_INSIDER_RISK:
            return rights_management_insider_risk()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.RIGHTS_MANAGEMENT_EBF_DATA:
            return rights_management_ebf_data()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.DICTIONARY_DATA_OXFORD:
            return dictionary_data_oxford()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.DICTIONARY_DATA_LE_ROBERT:
            return dictionary_data_le_robert()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.ENTITY_TEXT_FEATURES:
            return entity_text_features()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.AR_ONBOARDING_TEST:
            return ar_onboarding_test()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.AR_ONBOARDING_TEST2:
            return ar_onboarding_test2()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MATERIALIZED_ENRICHER_INTERNAL:
            return materialized_enricher_internal()
        if self is StorageGraphBfgTripleProvenanceAccessRequired.MATERIALIZED_SCUBED_INTERNAL:
            return materialized_scubed_internal()
