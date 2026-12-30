

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryApiItagSpecificMetadataGenus(enum.StrEnum):
    """
    The Venom Genus that this transcode was produced for.
    """

    GENUS_UNKNOWN = "GENUS_UNKNOWN"
    GENUS_YT_HIGH_VALUE_CONTENT = "GENUS_YT_HIGH_VALUE_CONTENT"
    GENUS_YT_USER_GENERATED_CONTENT = "GENUS_YT_USER_GENERATED_CONTENT"
    GENUS_GMAIL = "GENUS_GMAIL"
    GENUS_KIDS_HUB = "GENUS_KIDS_HUB"
    GENUS_YOUTUBE_DIRECTOR = "GENUS_YOUTUBE_DIRECTOR"
    GENUS_DCLK_VIDEO_ADS = "GENUS_DCLK_VIDEO_ADS"
    GENUS_DAI_PODCAST = "GENUS_DAI_PODCAST"
    GENUS_TESTING = "GENUS_TESTING"
    GENUS_YT_UNPLUGGED_SVOD = "GENUS_YT_UNPLUGGED_SVOD"
    GENUS_YT_UNPLUGGED_DVR = "GENUS_YT_UNPLUGGED_DVR"
    GENUS_HVC_INGESTION = "GENUS_HVC_INGESTION"
    GENUS_DRIVE = "GENUS_DRIVE"
    GENUS_YT_LIGHTWEIGHT_VIDEO = "GENUS_YT_LIGHTWEIGHT_VIDEO"
    GENUS_ASK_QNA = "GENUS_ASK_QNA"
    GENUS_LOCAL_VIDEO = "GENUS_LOCAL_VIDEO"
    GENUS_PLAY_AUDIOBOOKS = "GENUS_PLAY_AUDIOBOOKS"
    GENUS_HANGOUTS_CHAT = "GENUS_HANGOUTS_CHAT"
    GENUS_VIDEO_INTEREST_FEED = "GENUS_VIDEO_INTEREST_FEED"
    GENUS_YT_MUSIC = "GENUS_YT_MUSIC"
    GENUS_RECORDER = "GENUS_RECORDER"
    GENUS_YT_ORIGINAL_CONTENT = "GENUS_YT_ORIGINAL_CONTENT"
    GENUS_STAMP = "GENUS_STAMP"
    GENUS_BULLETIN_AUDIO = "GENUS_BULLETIN_AUDIO"
    GENUS_CRAWL = "GENUS_CRAWL"
    GENUS_PHOTOS = "GENUS_PHOTOS"
    GENUS_MATERIAL_GALLERY = "GENUS_MATERIAL_GALLERY"
    GENUS_YT_REFERENCE = "GENUS_YT_REFERENCE"
    GENUS_LENSLETS_VIDEOS = "GENUS_LENSLETS_VIDEOS"
    GENUS_BLOGGER = "GENUS_BLOGGER"
    GENUS_PODCASTS = "GENUS_PODCASTS"
    GENUS_OCEAN = "GENUS_OCEAN"
    GENUS_LMS = "GENUS_LMS"
    GENUS_WEB_VIDEO_ADS = "GENUS_WEB_VIDEO_ADS"
    GENUS_STUDIO = "GENUS_STUDIO"
    GENUS_YT_TDSD_REFERENCE = "GENUS_YT_TDSD_REFERENCE"
    GENUS_WEB_STORY = "GENUS_WEB_STORY"
    GENUS_NEST_CAMERA_CLOUD = "GENUS_NEST_CAMERA_CLOUD"
    GENUS_AREA120BLUEBIRD = "GENUS_AREA120_BLUEBIRD"
    GENUS_ARTS_AND_CULTURE = "GENUS_ARTS_AND_CULTURE"
    GENUS_DEMO = "GENUS_DEMO"
    GENUS_KARTO = "GENUS_KARTO"
    GENUS_CONTRIB_SERVICE_SHARED = "GENUS_CONTRIB_SERVICE_SHARED"
    GENUS_CONTRIB_SERVICE_GEO_UGC = "GENUS_CONTRIB_SERVICE_GEO_UGC"
    GENUS_CONTRIB_SERVICE_BARD_STORAGE = "GENUS_CONTRIB_SERVICE_BARD_STORAGE"
    GENUS_SEARCH_SPORTS = "GENUS_SEARCH_SPORTS"
    GENUS_BUSINESSMESSAGING = "GENUS_BUSINESSMESSAGING"
    GENUS_AERIAL_VIEW = "GENUS_AERIAL_VIEW"
    GENUS_DOCS_FLIX_RENDER = "GENUS_DOCS_FLIX_RENDER"
    GENUS_SHOPPING = "GENUS_SHOPPING"

    def visit(
        self,
        genus_unknown: typing.Callable[[], T_Result],
        genus_yt_high_value_content: typing.Callable[[], T_Result],
        genus_yt_user_generated_content: typing.Callable[[], T_Result],
        genus_gmail: typing.Callable[[], T_Result],
        genus_kids_hub: typing.Callable[[], T_Result],
        genus_youtube_director: typing.Callable[[], T_Result],
        genus_dclk_video_ads: typing.Callable[[], T_Result],
        genus_dai_podcast: typing.Callable[[], T_Result],
        genus_testing: typing.Callable[[], T_Result],
        genus_yt_unplugged_svod: typing.Callable[[], T_Result],
        genus_yt_unplugged_dvr: typing.Callable[[], T_Result],
        genus_hvc_ingestion: typing.Callable[[], T_Result],
        genus_drive: typing.Callable[[], T_Result],
        genus_yt_lightweight_video: typing.Callable[[], T_Result],
        genus_ask_qna: typing.Callable[[], T_Result],
        genus_local_video: typing.Callable[[], T_Result],
        genus_play_audiobooks: typing.Callable[[], T_Result],
        genus_hangouts_chat: typing.Callable[[], T_Result],
        genus_video_interest_feed: typing.Callable[[], T_Result],
        genus_yt_music: typing.Callable[[], T_Result],
        genus_recorder: typing.Callable[[], T_Result],
        genus_yt_original_content: typing.Callable[[], T_Result],
        genus_stamp: typing.Callable[[], T_Result],
        genus_bulletin_audio: typing.Callable[[], T_Result],
        genus_crawl: typing.Callable[[], T_Result],
        genus_photos: typing.Callable[[], T_Result],
        genus_material_gallery: typing.Callable[[], T_Result],
        genus_yt_reference: typing.Callable[[], T_Result],
        genus_lenslets_videos: typing.Callable[[], T_Result],
        genus_blogger: typing.Callable[[], T_Result],
        genus_podcasts: typing.Callable[[], T_Result],
        genus_ocean: typing.Callable[[], T_Result],
        genus_lms: typing.Callable[[], T_Result],
        genus_web_video_ads: typing.Callable[[], T_Result],
        genus_studio: typing.Callable[[], T_Result],
        genus_yt_tdsd_reference: typing.Callable[[], T_Result],
        genus_web_story: typing.Callable[[], T_Result],
        genus_nest_camera_cloud: typing.Callable[[], T_Result],
        genus_area120bluebird: typing.Callable[[], T_Result],
        genus_arts_and_culture: typing.Callable[[], T_Result],
        genus_demo: typing.Callable[[], T_Result],
        genus_karto: typing.Callable[[], T_Result],
        genus_contrib_service_shared: typing.Callable[[], T_Result],
        genus_contrib_service_geo_ugc: typing.Callable[[], T_Result],
        genus_contrib_service_bard_storage: typing.Callable[[], T_Result],
        genus_search_sports: typing.Callable[[], T_Result],
        genus_businessmessaging: typing.Callable[[], T_Result],
        genus_aerial_view: typing.Callable[[], T_Result],
        genus_docs_flix_render: typing.Callable[[], T_Result],
        genus_shopping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_UNKNOWN:
            return genus_unknown()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_HIGH_VALUE_CONTENT:
            return genus_yt_high_value_content()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_USER_GENERATED_CONTENT:
            return genus_yt_user_generated_content()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_GMAIL:
            return genus_gmail()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_KIDS_HUB:
            return genus_kids_hub()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YOUTUBE_DIRECTOR:
            return genus_youtube_director()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_DCLK_VIDEO_ADS:
            return genus_dclk_video_ads()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_DAI_PODCAST:
            return genus_dai_podcast()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_TESTING:
            return genus_testing()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_UNPLUGGED_SVOD:
            return genus_yt_unplugged_svod()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_UNPLUGGED_DVR:
            return genus_yt_unplugged_dvr()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_HVC_INGESTION:
            return genus_hvc_ingestion()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_DRIVE:
            return genus_drive()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_LIGHTWEIGHT_VIDEO:
            return genus_yt_lightweight_video()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_ASK_QNA:
            return genus_ask_qna()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_LOCAL_VIDEO:
            return genus_local_video()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_PLAY_AUDIOBOOKS:
            return genus_play_audiobooks()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_HANGOUTS_CHAT:
            return genus_hangouts_chat()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_VIDEO_INTEREST_FEED:
            return genus_video_interest_feed()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_MUSIC:
            return genus_yt_music()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_RECORDER:
            return genus_recorder()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_ORIGINAL_CONTENT:
            return genus_yt_original_content()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_STAMP:
            return genus_stamp()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_BULLETIN_AUDIO:
            return genus_bulletin_audio()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_CRAWL:
            return genus_crawl()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_PHOTOS:
            return genus_photos()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_MATERIAL_GALLERY:
            return genus_material_gallery()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_REFERENCE:
            return genus_yt_reference()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_LENSLETS_VIDEOS:
            return genus_lenslets_videos()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_BLOGGER:
            return genus_blogger()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_PODCASTS:
            return genus_podcasts()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_OCEAN:
            return genus_ocean()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_LMS:
            return genus_lms()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_WEB_VIDEO_ADS:
            return genus_web_video_ads()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_STUDIO:
            return genus_studio()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_YT_TDSD_REFERENCE:
            return genus_yt_tdsd_reference()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_WEB_STORY:
            return genus_web_story()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_NEST_CAMERA_CLOUD:
            return genus_nest_camera_cloud()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_AREA120BLUEBIRD:
            return genus_area120bluebird()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_ARTS_AND_CULTURE:
            return genus_arts_and_culture()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_DEMO:
            return genus_demo()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_KARTO:
            return genus_karto()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_CONTRIB_SERVICE_SHARED:
            return genus_contrib_service_shared()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_CONTRIB_SERVICE_GEO_UGC:
            return genus_contrib_service_geo_ugc()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_CONTRIB_SERVICE_BARD_STORAGE:
            return genus_contrib_service_bard_storage()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_SEARCH_SPORTS:
            return genus_search_sports()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_BUSINESSMESSAGING:
            return genus_businessmessaging()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_AERIAL_VIEW:
            return genus_aerial_view()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_DOCS_FLIX_RENDER:
            return genus_docs_flix_render()
        if self is ImageRepositoryApiItagSpecificMetadataGenus.GENUS_SHOPPING:
            return genus_shopping()
