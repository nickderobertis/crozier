

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAssetsVenomVideoIdNs(enum.StrEnum):
    """
    LINT.ThenChange( //depot/google3/googledata/production/playbooks/video-assets/clients.md, //depot/google3/video/assets/venom/proto/namespace.proto ) REQUIRED.
    """

    NS_UNKNOWN = "NS_UNKNOWN"
    NS_YOUTUBE = "NS_YOUTUBE"
    NS_YOUTUBE_MEDIA = "NS_YOUTUBE_MEDIA"
    NS_KIDS_HUB = "NS_KIDS_HUB"
    NS_GMAIL = "NS_GMAIL"
    NS_YOUTUBE_DIRECTOR = "NS_YOUTUBE_DIRECTOR"
    NS_DCLK_VIDEO_ADS = "NS_DCLK_VIDEO_ADS"
    NS_TESTING = "NS_TESTING"
    NS_HVC_INGESTION = "NS_HVC_INGESTION"
    NS_DRIVE = "NS_DRIVE"
    NS_ASK_QNA = "NS_ASK_QNA"
    NS_LOCAL_VIDEO = "NS_LOCAL_VIDEO"
    NS_PLAY_AUDIOBOOKS = "NS_PLAY_AUDIOBOOKS"
    NS_HANGOUTS_CHAT = "NS_HANGOUTS_CHAT"
    NS_VIDEO_INTEREST_FEED = "NS_VIDEO_INTEREST_FEED"
    NS_RECORDER = "NS_RECORDER"
    NS_STAMP = "NS_STAMP"
    NS_CRAWL = "NS_CRAWL"
    NS_PHOTOS = "NS_PHOTOS"
    NS_MATERIAL_GALLERY = "NS_MATERIAL_GALLERY"
    NS_YT_REFERENCE = "NS_YT_REFERENCE"
    NS_LENSLETS_VIDEOS = "NS_LENSLETS_VIDEOS"
    NS_BLOGGER = "NS_BLOGGER"
    NS_OCEAN = "NS_OCEAN"
    NS_OCEAN_DEV = "NS_OCEAN_DEV"
    NS_ADORA = "NS_ADORA"
    NS_WEB_VIDEO_ADS = "NS_WEB_VIDEO_ADS"
    NS_STUDIO = "NS_STUDIO"
    NS_YT_TDSD_REFERENCE = "NS_YT_TDSD_REFERENCE"
    NS_WEB_STORY = "NS_WEB_STORY"
    NS_NEST_CAMERA_CLOUD = "NS_NEST_CAMERA_CLOUD"
    NS_AREA120BLUEBIRD = "NS_AREA120_BLUEBIRD"
    NS_ARTS_AND_CULTURE = "NS_ARTS_AND_CULTURE"
    NS_DAI_PODCAST = "NS_DAI_PODCAST"
    NS_DEMO = "NS_DEMO"
    NS_KARTO = "NS_KARTO"
    NS_CONTRIB_SERVICE_SHARED = "NS_CONTRIB_SERVICE_SHARED"
    NS_CONTRIB_SERVICE_GEO_UGC = "NS_CONTRIB_SERVICE_GEO_UGC"
    NS_CONTRIB_SERVICE_BARD_STORAGE = "NS_CONTRIB_SERVICE_BARD_STORAGE"
    NS_SEARCH_SPORTS = "NS_SEARCH_SPORTS"
    NS_BUSINESSMESSAGING = "NS_BUSINESSMESSAGING"
    NS_AERIAL_VIEW = "NS_AERIAL_VIEW"
    NS_DOCS_FLIX_RENDER = "NS_DOCS_FLIX_RENDER"
    NS_SHOPPING = "NS_SHOPPING"

    def visit(
        self,
        ns_unknown: typing.Callable[[], T_Result],
        ns_youtube: typing.Callable[[], T_Result],
        ns_youtube_media: typing.Callable[[], T_Result],
        ns_kids_hub: typing.Callable[[], T_Result],
        ns_gmail: typing.Callable[[], T_Result],
        ns_youtube_director: typing.Callable[[], T_Result],
        ns_dclk_video_ads: typing.Callable[[], T_Result],
        ns_testing: typing.Callable[[], T_Result],
        ns_hvc_ingestion: typing.Callable[[], T_Result],
        ns_drive: typing.Callable[[], T_Result],
        ns_ask_qna: typing.Callable[[], T_Result],
        ns_local_video: typing.Callable[[], T_Result],
        ns_play_audiobooks: typing.Callable[[], T_Result],
        ns_hangouts_chat: typing.Callable[[], T_Result],
        ns_video_interest_feed: typing.Callable[[], T_Result],
        ns_recorder: typing.Callable[[], T_Result],
        ns_stamp: typing.Callable[[], T_Result],
        ns_crawl: typing.Callable[[], T_Result],
        ns_photos: typing.Callable[[], T_Result],
        ns_material_gallery: typing.Callable[[], T_Result],
        ns_yt_reference: typing.Callable[[], T_Result],
        ns_lenslets_videos: typing.Callable[[], T_Result],
        ns_blogger: typing.Callable[[], T_Result],
        ns_ocean: typing.Callable[[], T_Result],
        ns_ocean_dev: typing.Callable[[], T_Result],
        ns_adora: typing.Callable[[], T_Result],
        ns_web_video_ads: typing.Callable[[], T_Result],
        ns_studio: typing.Callable[[], T_Result],
        ns_yt_tdsd_reference: typing.Callable[[], T_Result],
        ns_web_story: typing.Callable[[], T_Result],
        ns_nest_camera_cloud: typing.Callable[[], T_Result],
        ns_area120bluebird: typing.Callable[[], T_Result],
        ns_arts_and_culture: typing.Callable[[], T_Result],
        ns_dai_podcast: typing.Callable[[], T_Result],
        ns_demo: typing.Callable[[], T_Result],
        ns_karto: typing.Callable[[], T_Result],
        ns_contrib_service_shared: typing.Callable[[], T_Result],
        ns_contrib_service_geo_ugc: typing.Callable[[], T_Result],
        ns_contrib_service_bard_storage: typing.Callable[[], T_Result],
        ns_search_sports: typing.Callable[[], T_Result],
        ns_businessmessaging: typing.Callable[[], T_Result],
        ns_aerial_view: typing.Callable[[], T_Result],
        ns_docs_flix_render: typing.Callable[[], T_Result],
        ns_shopping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoAssetsVenomVideoIdNs.NS_UNKNOWN:
            return ns_unknown()
        if self is VideoAssetsVenomVideoIdNs.NS_YOUTUBE:
            return ns_youtube()
        if self is VideoAssetsVenomVideoIdNs.NS_YOUTUBE_MEDIA:
            return ns_youtube_media()
        if self is VideoAssetsVenomVideoIdNs.NS_KIDS_HUB:
            return ns_kids_hub()
        if self is VideoAssetsVenomVideoIdNs.NS_GMAIL:
            return ns_gmail()
        if self is VideoAssetsVenomVideoIdNs.NS_YOUTUBE_DIRECTOR:
            return ns_youtube_director()
        if self is VideoAssetsVenomVideoIdNs.NS_DCLK_VIDEO_ADS:
            return ns_dclk_video_ads()
        if self is VideoAssetsVenomVideoIdNs.NS_TESTING:
            return ns_testing()
        if self is VideoAssetsVenomVideoIdNs.NS_HVC_INGESTION:
            return ns_hvc_ingestion()
        if self is VideoAssetsVenomVideoIdNs.NS_DRIVE:
            return ns_drive()
        if self is VideoAssetsVenomVideoIdNs.NS_ASK_QNA:
            return ns_ask_qna()
        if self is VideoAssetsVenomVideoIdNs.NS_LOCAL_VIDEO:
            return ns_local_video()
        if self is VideoAssetsVenomVideoIdNs.NS_PLAY_AUDIOBOOKS:
            return ns_play_audiobooks()
        if self is VideoAssetsVenomVideoIdNs.NS_HANGOUTS_CHAT:
            return ns_hangouts_chat()
        if self is VideoAssetsVenomVideoIdNs.NS_VIDEO_INTEREST_FEED:
            return ns_video_interest_feed()
        if self is VideoAssetsVenomVideoIdNs.NS_RECORDER:
            return ns_recorder()
        if self is VideoAssetsVenomVideoIdNs.NS_STAMP:
            return ns_stamp()
        if self is VideoAssetsVenomVideoIdNs.NS_CRAWL:
            return ns_crawl()
        if self is VideoAssetsVenomVideoIdNs.NS_PHOTOS:
            return ns_photos()
        if self is VideoAssetsVenomVideoIdNs.NS_MATERIAL_GALLERY:
            return ns_material_gallery()
        if self is VideoAssetsVenomVideoIdNs.NS_YT_REFERENCE:
            return ns_yt_reference()
        if self is VideoAssetsVenomVideoIdNs.NS_LENSLETS_VIDEOS:
            return ns_lenslets_videos()
        if self is VideoAssetsVenomVideoIdNs.NS_BLOGGER:
            return ns_blogger()
        if self is VideoAssetsVenomVideoIdNs.NS_OCEAN:
            return ns_ocean()
        if self is VideoAssetsVenomVideoIdNs.NS_OCEAN_DEV:
            return ns_ocean_dev()
        if self is VideoAssetsVenomVideoIdNs.NS_ADORA:
            return ns_adora()
        if self is VideoAssetsVenomVideoIdNs.NS_WEB_VIDEO_ADS:
            return ns_web_video_ads()
        if self is VideoAssetsVenomVideoIdNs.NS_STUDIO:
            return ns_studio()
        if self is VideoAssetsVenomVideoIdNs.NS_YT_TDSD_REFERENCE:
            return ns_yt_tdsd_reference()
        if self is VideoAssetsVenomVideoIdNs.NS_WEB_STORY:
            return ns_web_story()
        if self is VideoAssetsVenomVideoIdNs.NS_NEST_CAMERA_CLOUD:
            return ns_nest_camera_cloud()
        if self is VideoAssetsVenomVideoIdNs.NS_AREA120BLUEBIRD:
            return ns_area120bluebird()
        if self is VideoAssetsVenomVideoIdNs.NS_ARTS_AND_CULTURE:
            return ns_arts_and_culture()
        if self is VideoAssetsVenomVideoIdNs.NS_DAI_PODCAST:
            return ns_dai_podcast()
        if self is VideoAssetsVenomVideoIdNs.NS_DEMO:
            return ns_demo()
        if self is VideoAssetsVenomVideoIdNs.NS_KARTO:
            return ns_karto()
        if self is VideoAssetsVenomVideoIdNs.NS_CONTRIB_SERVICE_SHARED:
            return ns_contrib_service_shared()
        if self is VideoAssetsVenomVideoIdNs.NS_CONTRIB_SERVICE_GEO_UGC:
            return ns_contrib_service_geo_ugc()
        if self is VideoAssetsVenomVideoIdNs.NS_CONTRIB_SERVICE_BARD_STORAGE:
            return ns_contrib_service_bard_storage()
        if self is VideoAssetsVenomVideoIdNs.NS_SEARCH_SPORTS:
            return ns_search_sports()
        if self is VideoAssetsVenomVideoIdNs.NS_BUSINESSMESSAGING:
            return ns_businessmessaging()
        if self is VideoAssetsVenomVideoIdNs.NS_AERIAL_VIEW:
            return ns_aerial_view()
        if self is VideoAssetsVenomVideoIdNs.NS_DOCS_FLIX_RENDER:
            return ns_docs_flix_render()
        if self is VideoAssetsVenomVideoIdNs.NS_SHOPPING:
            return ns_shopping()
