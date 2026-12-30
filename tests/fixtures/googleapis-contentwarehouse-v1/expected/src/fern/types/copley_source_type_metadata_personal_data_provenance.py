

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CopleySourceTypeMetadataPersonalDataProvenance(enum.StrEnum):
    PERSONAL_SOURCE_UNKNOWN = "PERSONAL_SOURCE_UNKNOWN"
    PERSONAL_SOURCE_GMAIL = "PERSONAL_SOURCE_GMAIL"
    PERSONAL_SOURCE_CALENDAR = "PERSONAL_SOURCE_CALENDAR"
    PERSONAL_SOURCE_MAPS_ALIAS = "PERSONAL_SOURCE_MAPS_ALIAS"
    PERSONAL_SOURCE_FOCUS = "PERSONAL_SOURCE_FOCUS"
    PERSONAL_SOURCE_FOCUS_CONSISTENT = "PERSONAL_SOURCE_FOCUS_CONSISTENT"
    PERSONAL_SOURCE_FOCUS_TOP_N_CONTACTS = "PERSONAL_SOURCE_FOCUS_TOP_N_CONTACTS"
    PERSONAL_SOURCE_ASSISTANT_CONTACT_AFFINITY = "PERSONAL_SOURCE_ASSISTANT_CONTACT_AFFINITY"
    PERSONAL_SOURCE_ASSISTANT_MEMORY = "PERSONAL_SOURCE_ASSISTANT_MEMORY"
    PERSONAL_SOURCE_PWS = "PERSONAL_SOURCE_PWS"
    PERSONAL_SOURCE_HOUSEHOLD = "PERSONAL_SOURCE_HOUSEHOLD"
    PERSONAL_SOURCE_HULK_PLACES = "PERSONAL_SOURCE_HULK_PLACES"
    PERSONAL_SOURCE_FOCUS_OWNER = "PERSONAL_SOURCE_FOCUS_OWNER"
    PERSONAL_SOURCE_WHITEPAGES = "PERSONAL_SOURCE_WHITEPAGES"
    PERSONAL_SOURCE_ASSISTANT_DEVICES = "PERSONAL_SOURCE_ASSISTANT_DEVICES"
    PERSONAL_SOURCE_TEACH_LEARN = "PERSONAL_SOURCE_TEACH_LEARN"
    PERSONAL_SOURCE_GELLER_ANSWERS = "PERSONAL_SOURCE_GELLER_ANSWERS"
    PERSONAL_SOURCE_LAMS_SETTINGS = "PERSONAL_SOURCE_LAMS_SETTINGS"
    PERSONAL_SOURCE_GAIA = "PERSONAL_SOURCE_GAIA"
    PERSONAL_SOURCE_XTALK = "PERSONAL_SOURCE_XTALK"
    PERSONAL_SOURCE_MOVIE_DIALOG = "PERSONAL_SOURCE_MOVIE_DIALOG"
    PERSONAL_SOURCE_MEDIA_HABITUAL_CACHE = "PERSONAL_SOURCE_MEDIA_HABITUAL_CACHE"
    PERSONAL_SOURCE_PERSONAL_TOPICSERVER = "PERSONAL_SOURCE_PERSONAL_TOPICSERVER"
    PERSONAL_SOURCE_PHOTO_LABELS = "PERSONAL_SOURCE_PHOTO_LABELS"
    PERSONAL_SOURCE_PEOPLE_API = "PERSONAL_SOURCE_PEOPLE_API"
    PERSONAL_SOURCE_CONTEXT_API = "PERSONAL_SOURCE_CONTEXT_API"
    PERSONAL_SOURCE_MUSIC_PREFERRED_PROVIDER = "PERSONAL_SOURCE_MUSIC_PREFERRED_PROVIDER"
    PERSONAL_SOURCE_STASH = "PERSONAL_SOURCE_STASH"
    PERSONAL_SOURCE_SMART_HOME_DEVICES = "PERSONAL_SOURCE_SMART_HOME_DEVICES"
    PERSONAL_SOURCE_DEVICE_STATES = "PERSONAL_SOURCE_DEVICE_STATES"
    PERSONAL_SOURCE_HANDBAG_PERSONALIZED_WEBREF_ENTITIES = "PERSONAL_SOURCE_HANDBAG_PERSONALIZED_WEBREF_ENTITIES"
    PERSONAL_GRAPH_PEOPLE_SIGNAL_POST_PROCESSING = "PERSONAL_GRAPH_PEOPLE_SIGNAL_POST_PROCESSING"
    PERSONAL_SOURCE_PERSONALIZED_PRONUNCIATIONS = "PERSONAL_SOURCE_PERSONALIZED_PRONUNCIATIONS"
    PERSONAL_SOURCE_DEVICE_INSTALLED_APPS = "PERSONAL_SOURCE_DEVICE_INSTALLED_APPS"
    PERSONAL_SOURCE_CONTACT_AGGREGATED_DATA = "PERSONAL_SOURCE_CONTACT_AGGREGATED_DATA"
    PERSONAL_SOURCE_DYNAMIC_ENTITY_INDEX = "PERSONAL_SOURCE_DYNAMIC_ENTITY_INDEX"
    PERSONAL_SOURCE_STADIA = "PERSONAL_SOURCE_STADIA"
    PERSONAL_SOURCE_COMMUNAL_GROUP = "PERSONAL_SOURCE_COMMUNAL_GROUP"
    PERSONAL_SOURCE_LOCATION_SHARING = "PERSONAL_SOURCE_LOCATION_SHARING"
    PERSONAL_SOURCE_MAPS_SEARCH = "PERSONAL_SOURCE_MAPS_SEARCH"
    PERSONAL_SOURCE_MEDIA_USER_CONTEXT_INFO = "PERSONAL_SOURCE_MEDIA_USER_CONTEXT_INFO"
    PERSONAL_SOURCE_MEDIA_USER_ENTITIES = "PERSONAL_SOURCE_MEDIA_USER_ENTITIES"
    PERSONAL_SOURCE_DEVICE_SIGNED_IN_ACCOUNTS = "PERSONAL_SOURCE_DEVICE_SIGNED_IN_ACCOUNTS"
    PERSONAL_SOURCE_ASSISTANT_USER_PROFILES = "PERSONAL_SOURCE_ASSISTANT_USER_PROFILES"

    def visit(
        self,
        personal_source_unknown: typing.Callable[[], T_Result],
        personal_source_gmail: typing.Callable[[], T_Result],
        personal_source_calendar: typing.Callable[[], T_Result],
        personal_source_maps_alias: typing.Callable[[], T_Result],
        personal_source_focus: typing.Callable[[], T_Result],
        personal_source_focus_consistent: typing.Callable[[], T_Result],
        personal_source_focus_top_n_contacts: typing.Callable[[], T_Result],
        personal_source_assistant_contact_affinity: typing.Callable[[], T_Result],
        personal_source_assistant_memory: typing.Callable[[], T_Result],
        personal_source_pws: typing.Callable[[], T_Result],
        personal_source_household: typing.Callable[[], T_Result],
        personal_source_hulk_places: typing.Callable[[], T_Result],
        personal_source_focus_owner: typing.Callable[[], T_Result],
        personal_source_whitepages: typing.Callable[[], T_Result],
        personal_source_assistant_devices: typing.Callable[[], T_Result],
        personal_source_teach_learn: typing.Callable[[], T_Result],
        personal_source_geller_answers: typing.Callable[[], T_Result],
        personal_source_lams_settings: typing.Callable[[], T_Result],
        personal_source_gaia: typing.Callable[[], T_Result],
        personal_source_xtalk: typing.Callable[[], T_Result],
        personal_source_movie_dialog: typing.Callable[[], T_Result],
        personal_source_media_habitual_cache: typing.Callable[[], T_Result],
        personal_source_personal_topicserver: typing.Callable[[], T_Result],
        personal_source_photo_labels: typing.Callable[[], T_Result],
        personal_source_people_api: typing.Callable[[], T_Result],
        personal_source_context_api: typing.Callable[[], T_Result],
        personal_source_music_preferred_provider: typing.Callable[[], T_Result],
        personal_source_stash: typing.Callable[[], T_Result],
        personal_source_smart_home_devices: typing.Callable[[], T_Result],
        personal_source_device_states: typing.Callable[[], T_Result],
        personal_source_handbag_personalized_webref_entities: typing.Callable[[], T_Result],
        personal_graph_people_signal_post_processing: typing.Callable[[], T_Result],
        personal_source_personalized_pronunciations: typing.Callable[[], T_Result],
        personal_source_device_installed_apps: typing.Callable[[], T_Result],
        personal_source_contact_aggregated_data: typing.Callable[[], T_Result],
        personal_source_dynamic_entity_index: typing.Callable[[], T_Result],
        personal_source_stadia: typing.Callable[[], T_Result],
        personal_source_communal_group: typing.Callable[[], T_Result],
        personal_source_location_sharing: typing.Callable[[], T_Result],
        personal_source_maps_search: typing.Callable[[], T_Result],
        personal_source_media_user_context_info: typing.Callable[[], T_Result],
        personal_source_media_user_entities: typing.Callable[[], T_Result],
        personal_source_device_signed_in_accounts: typing.Callable[[], T_Result],
        personal_source_assistant_user_profiles: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_UNKNOWN:
            return personal_source_unknown()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_GMAIL:
            return personal_source_gmail()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_CALENDAR:
            return personal_source_calendar()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MAPS_ALIAS:
            return personal_source_maps_alias()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_FOCUS:
            return personal_source_focus()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_FOCUS_CONSISTENT:
            return personal_source_focus_consistent()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_FOCUS_TOP_N_CONTACTS:
            return personal_source_focus_top_n_contacts()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_ASSISTANT_CONTACT_AFFINITY:
            return personal_source_assistant_contact_affinity()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_ASSISTANT_MEMORY:
            return personal_source_assistant_memory()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_PWS:
            return personal_source_pws()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_HOUSEHOLD:
            return personal_source_household()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_HULK_PLACES:
            return personal_source_hulk_places()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_FOCUS_OWNER:
            return personal_source_focus_owner()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_WHITEPAGES:
            return personal_source_whitepages()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_ASSISTANT_DEVICES:
            return personal_source_assistant_devices()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_TEACH_LEARN:
            return personal_source_teach_learn()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_GELLER_ANSWERS:
            return personal_source_geller_answers()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_LAMS_SETTINGS:
            return personal_source_lams_settings()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_GAIA:
            return personal_source_gaia()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_XTALK:
            return personal_source_xtalk()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MOVIE_DIALOG:
            return personal_source_movie_dialog()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MEDIA_HABITUAL_CACHE:
            return personal_source_media_habitual_cache()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_PERSONAL_TOPICSERVER:
            return personal_source_personal_topicserver()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_PHOTO_LABELS:
            return personal_source_photo_labels()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_PEOPLE_API:
            return personal_source_people_api()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_CONTEXT_API:
            return personal_source_context_api()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MUSIC_PREFERRED_PROVIDER:
            return personal_source_music_preferred_provider()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_STASH:
            return personal_source_stash()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_SMART_HOME_DEVICES:
            return personal_source_smart_home_devices()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_DEVICE_STATES:
            return personal_source_device_states()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_HANDBAG_PERSONALIZED_WEBREF_ENTITIES:
            return personal_source_handbag_personalized_webref_entities()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_GRAPH_PEOPLE_SIGNAL_POST_PROCESSING:
            return personal_graph_people_signal_post_processing()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_PERSONALIZED_PRONUNCIATIONS:
            return personal_source_personalized_pronunciations()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_DEVICE_INSTALLED_APPS:
            return personal_source_device_installed_apps()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_CONTACT_AGGREGATED_DATA:
            return personal_source_contact_aggregated_data()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_DYNAMIC_ENTITY_INDEX:
            return personal_source_dynamic_entity_index()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_STADIA:
            return personal_source_stadia()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_COMMUNAL_GROUP:
            return personal_source_communal_group()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_LOCATION_SHARING:
            return personal_source_location_sharing()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MAPS_SEARCH:
            return personal_source_maps_search()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MEDIA_USER_CONTEXT_INFO:
            return personal_source_media_user_context_info()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_MEDIA_USER_ENTITIES:
            return personal_source_media_user_entities()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_DEVICE_SIGNED_IN_ACCOUNTS:
            return personal_source_device_signed_in_accounts()
        if self is CopleySourceTypeMetadataPersonalDataProvenance.PERSONAL_SOURCE_ASSISTANT_USER_PROFILES:
            return personal_source_assistant_user_profiles()
