

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRankSignalProtoType(enum.StrEnum):
    SIGNAL_UNKNOWN = "SIGNAL_UNKNOWN"
    SIGNAL_LENGTH = "SIGNAL_LENGTH"
    SIGNAL_AREA = "SIGNAL_AREA"
    SIGNAL_ADDRESS = "SIGNAL_ADDRESS"
    SIGNAL_LISTING = "SIGNAL_LISTING"
    SIGNAL_ROAD_PRIORITY = "SIGNAL_ROAD_PRIORITY"
    SIGNAL_POI_COUNT = "SIGNAL_POI_COUNT"
    SIGNAL_WEBSCORE = "SIGNAL_WEBSCORE"
    SIGNAL_PATHRADIUS_LENGTH_METERS = "SIGNAL_PATHRADIUS_LENGTH_METERS"
    SIGNAL_PATHRADIUS_LENGTH_SEGMENTS = "SIGNAL_PATHRADIUS_LENGTH_SEGMENTS"
    SIGNAL_PATHRADIUS_POPULARITY = "SIGNAL_PATHRADIUS_POPULARITY"
    SIGNAL_PEAK_ELEVATION_PROMINENCE = "SIGNAL_PEAK_ELEVATION_PROMINENCE"
    SIGNAL_ROAD_SEGMENT_COUNT = "SIGNAL_ROAD_SEGMENT_COUNT"
    SIGNAL_POI_SCORE = "SIGNAL_POI_SCORE"
    SIGNAL_ATTRACTIONS_SCORE = "SIGNAL_ATTRACTIONS_SCORE"
    SIGNAL_HAND_RANKED_LOCALITY_PROMINENCE = "SIGNAL_HAND_RANKED_LOCALITY_PROMINENCE"
    SIGNAL_POPULATION = "SIGNAL_POPULATION"
    SIGNAL_GDP = "SIGNAL_GDP"
    SIGNAL_EUROPA_CLASS = "SIGNAL_EUROPA_CLASS"
    SIGNAL_RMF_SOURCE_RANK = "SIGNAL_RMF_SOURCE_RANK"
    SIGNAL_MDS_SOURCE_RANK = "SIGNAL_MDS_SOURCE_RANK"
    SIGNAL_MULTINET_SOURCE_RANK = "SIGNAL_MULTINET_SOURCE_RANK"
    SIGNAL_LOCALXML_MANUAL_RANK = "SIGNAL_LOCALXML_MANUAL_RANK"
    SIGNAL_TRANSIT_LINE = "SIGNAL_TRANSIT_LINE"
    SIGNAL_TRANSIT_TRAIN_DEPARTURE_COUNT = "SIGNAL_TRANSIT_TRAIN_DEPARTURE_COUNT"
    SIGNAL_TRANSIT_METRO_DEPARTURE_COUNT = "SIGNAL_TRANSIT_METRO_DEPARTURE_COUNT"
    SIGNAL_TRANSIT_BUS_DEPARTURE_COUNT = "SIGNAL_TRANSIT_BUS_DEPARTURE_COUNT"
    SIGNAL_TRANSIT_OTHER_DEPARTURE_COUNT = "SIGNAL_TRANSIT_OTHER_DEPARTURE_COUNT"
    SIGNAL_TRANSIT_TRAIN_LINE_COUNT = "SIGNAL_TRANSIT_TRAIN_LINE_COUNT"
    SIGNAL_TRANSIT_METRO_LINE_COUNT = "SIGNAL_TRANSIT_METRO_LINE_COUNT"
    SIGNAL_TRANSIT_BUS_LINE_COUNT = "SIGNAL_TRANSIT_BUS_LINE_COUNT"
    SIGNAL_TRANSIT_OTHER_LINE_COUNT = "SIGNAL_TRANSIT_OTHER_LINE_COUNT"
    SIGNAL_TRANSIT_STATION_LOCAL_RANK = "SIGNAL_TRANSIT_STATION_LOCAL_RANK"
    SIGNAL_TRANSIT_STATION_GLOBAL_RANK = "SIGNAL_TRANSIT_STATION_GLOBAL_RANK"
    SIGNAL_ORION_LEVEL = "SIGNAL_ORION_LEVEL"
    SIGNAL_GEOCENTRE_ADDRESS_RANK = "SIGNAL_GEOCENTRE_ADDRESS_RANK"
    SIGNAL_GOOGLE3DWAREHOUSE_RANK = "SIGNAL_GOOGLE_3DWAREHOUSE_RANK"
    SIGNAL_SKENERGY_CATEGORY = "SIGNAL_SKENERGY_CATEGORY"
    SIGNAL_GOOGLE_GEOWIKI_USER_RANK = "SIGNAL_GOOGLE_GEOWIKI_USER_RANK"
    SIGNAL_WIKIPEDIA_ARTICLES = "SIGNAL_WIKIPEDIA_ARTICLES"
    SIGNAL_WIKIPEDIA_ARTICLES_IN_OFFICIAL_LANGUAGE = "SIGNAL_WIKIPEDIA_ARTICLES_IN_OFFICIAL_LANGUAGE"
    SIGNAL_KML_PLACEMARKS = "SIGNAL_KML_PLACEMARKS"
    SIGNAL_KML_SOURCES = "SIGNAL_KML_SOURCES"
    SIGNAL_PANORAMIO_USERS = "SIGNAL_PANORAMIO_USERS"
    SIGNAL_GOOGLE_MAPSHOP_USERS = "SIGNAL_GOOGLE_MAPSHOP_USERS"
    SIGNAL_GOOGLE_LOCALSEARCH_DIRECTORY_INFOS = "SIGNAL_GOOGLE_LOCALSEARCH_DIRECTORY_INFOS"
    SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKS = "SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKS"
    SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKTHROUGH_RATE = "SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKTHROUGH_RATE"
    SIGNAL_GOOGLE_RBL_CLICKS = "SIGNAL_GOOGLE_RBL_CLICKS"
    SIGNAL_GOOGLE_RBL_CLICK_FRACTION = "SIGNAL_GOOGLE_RBL_CLICK_FRACTION"
    SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK = "SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK"
    SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK_CONFIDENCE = "SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK_CONFIDENCE"
    SIGNAL_GOOGLE_REVIEWS = "SIGNAL_GOOGLE_REVIEWS"
    SIGNAL_GOOGLE_WEB_QUERYVOL = "SIGNAL_GOOGLE_WEB_QUERYVOL"
    SIGNAL_GOOGLE_WEBPAGE_REFERENCE_DOMAINS = "SIGNAL_GOOGLE_WEBPAGE_REFERENCE_DOMAINS"
    SIGNAL_GOOGLE_LISTING_IMPRESSIONS = "SIGNAL_GOOGLE_LISTING_IMPRESSIONS"
    SIGNAL_GOOGLE_INFOWINDOW_VIEWS = "SIGNAL_GOOGLE_INFOWINDOW_VIEWS"
    SIGNAL_GOOGLE_DIRECTION_REQUESTS = "SIGNAL_GOOGLE_DIRECTION_REQUESTS"
    SIGNAL_GOOGLE_HOMEPAGE_CLICKS = "SIGNAL_GOOGLE_HOMEPAGE_CLICKS"
    SIGNAL_GOOGLE_CHAIN_STORES = "SIGNAL_GOOGLE_CHAIN_STORES"
    SIGNAL_FLICKR_USERS = "SIGNAL_FLICKR_USERS"
    SIGNAL_GOOGLE_LEANBACK_TOURS = "SIGNAL_GOOGLE_LEANBACK_TOURS"
    SIGNAL_GOOGLE_LOCALSEARCH_PLACERANK = "SIGNAL_GOOGLE_LOCALSEARCH_PLACERANK"
    SIGNAL_WIKIPEDIA_WIKI_SCORE = "SIGNAL_WIKIPEDIA_WIKI_SCORE"
    SIGNAL_ZENRIN_CITY_CATEGORY = "SIGNAL_ZENRIN_CITY_CATEGORY"
    SIGNAL_ZENRIN_BUILDING_CLASS = "SIGNAL_ZENRIN_BUILDING_CLASS"
    SIGNAL_ZENRIN_PEAK_CLASS = "SIGNAL_ZENRIN_PEAK_CLASS"
    SIGNAL_PLACE_INSIGHTS_LANDMARK = "SIGNAL_PLACE_INSIGHTS_LANDMARK"
    SIGNAL_PLACE_INSIGHTS_POPULARITY = "SIGNAL_PLACE_INSIGHTS_POPULARITY"
    SIGNAL_PLACE_INSIGHTS_PROMINENCE = "SIGNAL_PLACE_INSIGHTS_PROMINENCE"
    SIGNAL_PLACE_INSIGHTS_APPROACHABILITY = "SIGNAL_PLACE_INSIGHTS_APPROACHABILITY"
    SIGNAL_PLACE_INSIGHTS_TOTAL_ROAD_SEGMENT_USAGE = "SIGNAL_PLACE_INSIGHTS_TOTAL_ROAD_SEGMENT_USAGE"

    def visit(
        self,
        signal_unknown: typing.Callable[[], T_Result],
        signal_length: typing.Callable[[], T_Result],
        signal_area: typing.Callable[[], T_Result],
        signal_address: typing.Callable[[], T_Result],
        signal_listing: typing.Callable[[], T_Result],
        signal_road_priority: typing.Callable[[], T_Result],
        signal_poi_count: typing.Callable[[], T_Result],
        signal_webscore: typing.Callable[[], T_Result],
        signal_pathradius_length_meters: typing.Callable[[], T_Result],
        signal_pathradius_length_segments: typing.Callable[[], T_Result],
        signal_pathradius_popularity: typing.Callable[[], T_Result],
        signal_peak_elevation_prominence: typing.Callable[[], T_Result],
        signal_road_segment_count: typing.Callable[[], T_Result],
        signal_poi_score: typing.Callable[[], T_Result],
        signal_attractions_score: typing.Callable[[], T_Result],
        signal_hand_ranked_locality_prominence: typing.Callable[[], T_Result],
        signal_population: typing.Callable[[], T_Result],
        signal_gdp: typing.Callable[[], T_Result],
        signal_europa_class: typing.Callable[[], T_Result],
        signal_rmf_source_rank: typing.Callable[[], T_Result],
        signal_mds_source_rank: typing.Callable[[], T_Result],
        signal_multinet_source_rank: typing.Callable[[], T_Result],
        signal_localxml_manual_rank: typing.Callable[[], T_Result],
        signal_transit_line: typing.Callable[[], T_Result],
        signal_transit_train_departure_count: typing.Callable[[], T_Result],
        signal_transit_metro_departure_count: typing.Callable[[], T_Result],
        signal_transit_bus_departure_count: typing.Callable[[], T_Result],
        signal_transit_other_departure_count: typing.Callable[[], T_Result],
        signal_transit_train_line_count: typing.Callable[[], T_Result],
        signal_transit_metro_line_count: typing.Callable[[], T_Result],
        signal_transit_bus_line_count: typing.Callable[[], T_Result],
        signal_transit_other_line_count: typing.Callable[[], T_Result],
        signal_transit_station_local_rank: typing.Callable[[], T_Result],
        signal_transit_station_global_rank: typing.Callable[[], T_Result],
        signal_orion_level: typing.Callable[[], T_Result],
        signal_geocentre_address_rank: typing.Callable[[], T_Result],
        signal_google3dwarehouse_rank: typing.Callable[[], T_Result],
        signal_skenergy_category: typing.Callable[[], T_Result],
        signal_google_geowiki_user_rank: typing.Callable[[], T_Result],
        signal_wikipedia_articles: typing.Callable[[], T_Result],
        signal_wikipedia_articles_in_official_language: typing.Callable[[], T_Result],
        signal_kml_placemarks: typing.Callable[[], T_Result],
        signal_kml_sources: typing.Callable[[], T_Result],
        signal_panoramio_users: typing.Callable[[], T_Result],
        signal_google_mapshop_users: typing.Callable[[], T_Result],
        signal_google_localsearch_directory_infos: typing.Callable[[], T_Result],
        signal_google_maps_navboost_clicks: typing.Callable[[], T_Result],
        signal_google_maps_navboost_clickthrough_rate: typing.Callable[[], T_Result],
        signal_google_rbl_clicks: typing.Callable[[], T_Result],
        signal_google_rbl_click_fraction: typing.Callable[[], T_Result],
        signal_google_authoritypage_pagerank: typing.Callable[[], T_Result],
        signal_google_authoritypage_pagerank_confidence: typing.Callable[[], T_Result],
        signal_google_reviews: typing.Callable[[], T_Result],
        signal_google_web_queryvol: typing.Callable[[], T_Result],
        signal_google_webpage_reference_domains: typing.Callable[[], T_Result],
        signal_google_listing_impressions: typing.Callable[[], T_Result],
        signal_google_infowindow_views: typing.Callable[[], T_Result],
        signal_google_direction_requests: typing.Callable[[], T_Result],
        signal_google_homepage_clicks: typing.Callable[[], T_Result],
        signal_google_chain_stores: typing.Callable[[], T_Result],
        signal_flickr_users: typing.Callable[[], T_Result],
        signal_google_leanback_tours: typing.Callable[[], T_Result],
        signal_google_localsearch_placerank: typing.Callable[[], T_Result],
        signal_wikipedia_wiki_score: typing.Callable[[], T_Result],
        signal_zenrin_city_category: typing.Callable[[], T_Result],
        signal_zenrin_building_class: typing.Callable[[], T_Result],
        signal_zenrin_peak_class: typing.Callable[[], T_Result],
        signal_place_insights_landmark: typing.Callable[[], T_Result],
        signal_place_insights_popularity: typing.Callable[[], T_Result],
        signal_place_insights_prominence: typing.Callable[[], T_Result],
        signal_place_insights_approachability: typing.Callable[[], T_Result],
        signal_place_insights_total_road_segment_usage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRankSignalProtoType.SIGNAL_UNKNOWN:
            return signal_unknown()
        if self is GeostoreRankSignalProtoType.SIGNAL_LENGTH:
            return signal_length()
        if self is GeostoreRankSignalProtoType.SIGNAL_AREA:
            return signal_area()
        if self is GeostoreRankSignalProtoType.SIGNAL_ADDRESS:
            return signal_address()
        if self is GeostoreRankSignalProtoType.SIGNAL_LISTING:
            return signal_listing()
        if self is GeostoreRankSignalProtoType.SIGNAL_ROAD_PRIORITY:
            return signal_road_priority()
        if self is GeostoreRankSignalProtoType.SIGNAL_POI_COUNT:
            return signal_poi_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_WEBSCORE:
            return signal_webscore()
        if self is GeostoreRankSignalProtoType.SIGNAL_PATHRADIUS_LENGTH_METERS:
            return signal_pathradius_length_meters()
        if self is GeostoreRankSignalProtoType.SIGNAL_PATHRADIUS_LENGTH_SEGMENTS:
            return signal_pathradius_length_segments()
        if self is GeostoreRankSignalProtoType.SIGNAL_PATHRADIUS_POPULARITY:
            return signal_pathradius_popularity()
        if self is GeostoreRankSignalProtoType.SIGNAL_PEAK_ELEVATION_PROMINENCE:
            return signal_peak_elevation_prominence()
        if self is GeostoreRankSignalProtoType.SIGNAL_ROAD_SEGMENT_COUNT:
            return signal_road_segment_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_POI_SCORE:
            return signal_poi_score()
        if self is GeostoreRankSignalProtoType.SIGNAL_ATTRACTIONS_SCORE:
            return signal_attractions_score()
        if self is GeostoreRankSignalProtoType.SIGNAL_HAND_RANKED_LOCALITY_PROMINENCE:
            return signal_hand_ranked_locality_prominence()
        if self is GeostoreRankSignalProtoType.SIGNAL_POPULATION:
            return signal_population()
        if self is GeostoreRankSignalProtoType.SIGNAL_GDP:
            return signal_gdp()
        if self is GeostoreRankSignalProtoType.SIGNAL_EUROPA_CLASS:
            return signal_europa_class()
        if self is GeostoreRankSignalProtoType.SIGNAL_RMF_SOURCE_RANK:
            return signal_rmf_source_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_MDS_SOURCE_RANK:
            return signal_mds_source_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_MULTINET_SOURCE_RANK:
            return signal_multinet_source_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_LOCALXML_MANUAL_RANK:
            return signal_localxml_manual_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_LINE:
            return signal_transit_line()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_TRAIN_DEPARTURE_COUNT:
            return signal_transit_train_departure_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_METRO_DEPARTURE_COUNT:
            return signal_transit_metro_departure_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_BUS_DEPARTURE_COUNT:
            return signal_transit_bus_departure_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_OTHER_DEPARTURE_COUNT:
            return signal_transit_other_departure_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_TRAIN_LINE_COUNT:
            return signal_transit_train_line_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_METRO_LINE_COUNT:
            return signal_transit_metro_line_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_BUS_LINE_COUNT:
            return signal_transit_bus_line_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_OTHER_LINE_COUNT:
            return signal_transit_other_line_count()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_STATION_LOCAL_RANK:
            return signal_transit_station_local_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_TRANSIT_STATION_GLOBAL_RANK:
            return signal_transit_station_global_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_ORION_LEVEL:
            return signal_orion_level()
        if self is GeostoreRankSignalProtoType.SIGNAL_GEOCENTRE_ADDRESS_RANK:
            return signal_geocentre_address_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE3DWAREHOUSE_RANK:
            return signal_google3dwarehouse_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_SKENERGY_CATEGORY:
            return signal_skenergy_category()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_GEOWIKI_USER_RANK:
            return signal_google_geowiki_user_rank()
        if self is GeostoreRankSignalProtoType.SIGNAL_WIKIPEDIA_ARTICLES:
            return signal_wikipedia_articles()
        if self is GeostoreRankSignalProtoType.SIGNAL_WIKIPEDIA_ARTICLES_IN_OFFICIAL_LANGUAGE:
            return signal_wikipedia_articles_in_official_language()
        if self is GeostoreRankSignalProtoType.SIGNAL_KML_PLACEMARKS:
            return signal_kml_placemarks()
        if self is GeostoreRankSignalProtoType.SIGNAL_KML_SOURCES:
            return signal_kml_sources()
        if self is GeostoreRankSignalProtoType.SIGNAL_PANORAMIO_USERS:
            return signal_panoramio_users()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_MAPSHOP_USERS:
            return signal_google_mapshop_users()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_LOCALSEARCH_DIRECTORY_INFOS:
            return signal_google_localsearch_directory_infos()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKS:
            return signal_google_maps_navboost_clicks()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_MAPS_NAVBOOST_CLICKTHROUGH_RATE:
            return signal_google_maps_navboost_clickthrough_rate()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_RBL_CLICKS:
            return signal_google_rbl_clicks()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_RBL_CLICK_FRACTION:
            return signal_google_rbl_click_fraction()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK:
            return signal_google_authoritypage_pagerank()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_AUTHORITYPAGE_PAGERANK_CONFIDENCE:
            return signal_google_authoritypage_pagerank_confidence()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_REVIEWS:
            return signal_google_reviews()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_WEB_QUERYVOL:
            return signal_google_web_queryvol()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_WEBPAGE_REFERENCE_DOMAINS:
            return signal_google_webpage_reference_domains()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_LISTING_IMPRESSIONS:
            return signal_google_listing_impressions()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_INFOWINDOW_VIEWS:
            return signal_google_infowindow_views()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_DIRECTION_REQUESTS:
            return signal_google_direction_requests()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_HOMEPAGE_CLICKS:
            return signal_google_homepage_clicks()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_CHAIN_STORES:
            return signal_google_chain_stores()
        if self is GeostoreRankSignalProtoType.SIGNAL_FLICKR_USERS:
            return signal_flickr_users()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_LEANBACK_TOURS:
            return signal_google_leanback_tours()
        if self is GeostoreRankSignalProtoType.SIGNAL_GOOGLE_LOCALSEARCH_PLACERANK:
            return signal_google_localsearch_placerank()
        if self is GeostoreRankSignalProtoType.SIGNAL_WIKIPEDIA_WIKI_SCORE:
            return signal_wikipedia_wiki_score()
        if self is GeostoreRankSignalProtoType.SIGNAL_ZENRIN_CITY_CATEGORY:
            return signal_zenrin_city_category()
        if self is GeostoreRankSignalProtoType.SIGNAL_ZENRIN_BUILDING_CLASS:
            return signal_zenrin_building_class()
        if self is GeostoreRankSignalProtoType.SIGNAL_ZENRIN_PEAK_CLASS:
            return signal_zenrin_peak_class()
        if self is GeostoreRankSignalProtoType.SIGNAL_PLACE_INSIGHTS_LANDMARK:
            return signal_place_insights_landmark()
        if self is GeostoreRankSignalProtoType.SIGNAL_PLACE_INSIGHTS_POPULARITY:
            return signal_place_insights_popularity()
        if self is GeostoreRankSignalProtoType.SIGNAL_PLACE_INSIGHTS_PROMINENCE:
            return signal_place_insights_prominence()
        if self is GeostoreRankSignalProtoType.SIGNAL_PLACE_INSIGHTS_APPROACHABILITY:
            return signal_place_insights_approachability()
        if self is GeostoreRankSignalProtoType.SIGNAL_PLACE_INSIGHTS_TOTAL_ROAD_SEGMENT_USAGE:
            return signal_place_insights_total_road_segment_usage()
