

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleActivityBackendDestinationStreamNamespace(enum.StrEnum):
    UNKNOWN_DESTINATION_NAMESPACE = "UNKNOWN_DESTINATION_NAMESPACE"
    SQUARES = "SQUARES"
    FOUNTAIN = "FOUNTAIN"
    PROFILE = "PROFILE"
    COLLEXIONS = "COLLEXIONS"
    TEST = "TEST"
    HIGHLIGHT = "HIGHLIGHT"
    SOCIETY = "SOCIETY"
    MEMEGEN = "MEMEGEN"
    PHOTOS = "PHOTOS"
    SUPPLY_CHAIN_CENTRAL = "SUPPLY_CHAIN_CENTRAL"
    PAISA = "PAISA"
    SOCIETY_CHAT = "SOCIETY_CHAT"
    PLUS_ENTERPRISE_LOG = "PLUS_ENTERPRISE_LOG"
    SEARCH_UGC = "SEARCH_UGC"
    LOUPE = "LOUPE"
    MINDSEARCH = "MINDSEARCH"
    SOS_LIVE_COMMENTS = "SOS_LIVE_COMMENTS"
    SBE_LOADTEST = "SBE_LOADTEST"
    SYSTEM1 = "SYSTEM1"
    G_PLUS = "G_PLUS"
    YOUTUBE = "YOUTUBE"
    EVENTS = "EVENTS"
    DEPRECATED_COLLECTIONS = "DEPRECATED_COLLECTIONS"
    REVIEWS = "REVIEWS"
    BACKSTAGE = "BACKSTAGE"
    SPACES = "SPACES"

    def visit(
        self,
        unknown_destination_namespace: typing.Callable[[], T_Result],
        squares: typing.Callable[[], T_Result],
        fountain: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        collexions: typing.Callable[[], T_Result],
        test: typing.Callable[[], T_Result],
        highlight: typing.Callable[[], T_Result],
        society: typing.Callable[[], T_Result],
        memegen: typing.Callable[[], T_Result],
        photos: typing.Callable[[], T_Result],
        supply_chain_central: typing.Callable[[], T_Result],
        paisa: typing.Callable[[], T_Result],
        society_chat: typing.Callable[[], T_Result],
        plus_enterprise_log: typing.Callable[[], T_Result],
        search_ugc: typing.Callable[[], T_Result],
        loupe: typing.Callable[[], T_Result],
        mindsearch: typing.Callable[[], T_Result],
        sos_live_comments: typing.Callable[[], T_Result],
        sbe_loadtest: typing.Callable[[], T_Result],
        system1: typing.Callable[[], T_Result],
        g_plus: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        events: typing.Callable[[], T_Result],
        deprecated_collections: typing.Callable[[], T_Result],
        reviews: typing.Callable[[], T_Result],
        backstage: typing.Callable[[], T_Result],
        spaces: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.UNKNOWN_DESTINATION_NAMESPACE:
            return unknown_destination_namespace()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SQUARES:
            return squares()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.FOUNTAIN:
            return fountain()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.PROFILE:
            return profile()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.COLLEXIONS:
            return collexions()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.TEST:
            return test()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.HIGHLIGHT:
            return highlight()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SOCIETY:
            return society()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.MEMEGEN:
            return memegen()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.PHOTOS:
            return photos()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SUPPLY_CHAIN_CENTRAL:
            return supply_chain_central()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.PAISA:
            return paisa()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SOCIETY_CHAT:
            return society_chat()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.PLUS_ENTERPRISE_LOG:
            return plus_enterprise_log()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SEARCH_UGC:
            return search_ugc()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.LOUPE:
            return loupe()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.MINDSEARCH:
            return mindsearch()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SOS_LIVE_COMMENTS:
            return sos_live_comments()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SBE_LOADTEST:
            return sbe_loadtest()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SYSTEM1:
            return system1()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.G_PLUS:
            return g_plus()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.YOUTUBE:
            return youtube()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.EVENTS:
            return events()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.DEPRECATED_COLLECTIONS:
            return deprecated_collections()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.REVIEWS:
            return reviews()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.BACKSTAGE:
            return backstage()
        if self is AppsPeopleActivityBackendDestinationStreamNamespace.SPACES:
            return spaces()
