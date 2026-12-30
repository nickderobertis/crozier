

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsClusteringMiniStanzaCreationDevice(enum.StrEnum):
    """
    The creation device. Derived from shares:yt_creation_device
    """

    UNKNOWN_INTERFACE = "UNKNOWN_INTERFACE"
    WEB = "WEB"
    WEB_GAMING = "WEB_GAMING"
    WEB_MUSIC = "WEB_MUSIC"
    WEB_MUSIC_EMBEDDED_PLAYER = "WEB_MUSIC_EMBEDDED_PLAYER"
    WEB_REMIX = "WEB_REMIX"
    WEB_EXPERIMENTS = "WEB_EXPERIMENTS"
    WEB_MOVIES = "WEB_MOVIES"
    WEB_HEROES = "WEB_HEROES"
    WEB_CREATOR = "WEB_CREATOR"
    WEB_LIVE_STREAMING = "WEB_LIVE_STREAMING"
    WEB_KIDS = "WEB_KIDS"
    WEB_INTERNAL_ANALYTICS = "WEB_INTERNAL_ANALYTICS"
    WEB_PARENT_TOOLS = "WEB_PARENT_TOOLS"
    WEB_PHONE_VERIFICATION = "WEB_PHONE_VERIFICATION"
    WEB_SHOPPING_EXTENSION = "WEB_SHOPPING_EXTENSION"
    WEB_EMBEDDED_PLAYER = "WEB_EMBEDDED_PLAYER"
    WEB_EFFECT_MAKER = "WEB_EFFECT_MAKER"
    WEB_UNPLUGGED = "WEB_UNPLUGGED"
    WEB_UNPLUGGED_ONBOARDING = "WEB_UNPLUGGED_ONBOARDING"
    WEB_UNPLUGGED_OPS = "WEB_UNPLUGGED_OPS"
    WEB_UNPLUGGED_PUBLIC = "WEB_UNPLUGGED_PUBLIC"
    MWEB = "MWEB"
    MWEB_TIER2 = "MWEB_TIER_2"
    ANDROID = "ANDROID"
    ANDROID_CASUAL = "ANDROID_CASUAL"
    ANDROID_CREATOR = "ANDROID_CREATOR"
    ANDROID_GAMING = "ANDROID_GAMING"
    ANDROID_KIDS = "ANDROID_KIDS"
    ANDROID_INSTANT = "ANDROID_INSTANT"
    ANDROID_MUSIC = "ANDROID_MUSIC"
    ANDROID_TESTSUITE = "ANDROID_TESTSUITE"
    ANDROID_UNPLUGGED = "ANDROID_UNPLUGGED"
    ANDROID_VR = "ANDROID_VR"
    ANDROID_WITNESS = "ANDROID_WITNESS"
    ANDROID_SPORTS = "ANDROID_SPORTS"
    ANDROID_LITE = "ANDROID_LITE"
    ANDROID_MOVIES = "ANDROID_MOVIES"
    ANDROID_EMBEDDED_PLAYER = "ANDROID_EMBEDDED_PLAYER"
    ANDROID_PRODUCER = "ANDROID_PRODUCER"
    IOSAPPLE = "IOSAPPLE"
    IOS = "IOS"
    IOS_CREATOR = "IOS_CREATOR"
    IOS_DIRECTOR = "IOS_DIRECTOR"
    IOS_GAMING = "IOS_GAMING"
    IOS_INSTANT = "IOS_INSTANT"
    IOS_KIDS = "IOS_KIDS"
    IOS_LIVE_CREATION_EXTENSION = "IOS_LIVE_CREATION_EXTENSION"
    IOS_MESSAGES_EXTENSION = "IOS_MESSAGES_EXTENSION"
    IOS_MUSIC = "IOS_MUSIC"
    IOS_TABLOID = "IOS_TABLOID"
    IOS_UNPLUGGED = "IOS_UNPLUGGED"
    IOS_WITNESS = "IOS_WITNESS"
    IOS_SPORTS = "IOS_SPORTS"
    IOS_EMBEDDED_PLAYER = "IOS_EMBEDDED_PLAYER"
    IOS_MOVIES = "IOS_MOVIES"
    IOS_PILOT_STUDIO = "IOS_PILOT_STUDIO"
    IOS_UPTIME = "IOS_UPTIME"
    IOS_PRODUCER = "IOS_PRODUCER"
    OTHERAPP = "OTHERAPP"
    TVHTML5 = "TVHTML5"
    TVHTML5AUDIO = "TVHTML5_AUDIO"
    TVHTML5CAST = "TVHTML5_CAST"
    TVHTML5KIDS = "TVHTML5_KIDS"
    TVHTML5FOR_KIDS = "TVHTML5_FOR_KIDS"
    TVHTML5MOVIES = "TVHTML5_MOVIES"
    TVHTML5SIMPLY = "TVHTML5_SIMPLY"
    TVHTML5SIMPLY_EMBEDDED_PLAYER = "TVHTML5_SIMPLY_EMBEDDED_PLAYER"
    TVHTML5UNPLUGGED = "TVHTML5_UNPLUGGED"
    TVHTML5VR = "TVHTML5_VR"
    TVHTML5YONGLE = "TVHTML5_YONGLE"
    TVLITE = "TVLITE"
    TV_UNPLUGGED_CAST = "TV_UNPLUGGED_CAST"
    TV_UNPLUGGED_ANDROID = "TV_UNPLUGGED_ANDROID"
    XL = "XL"
    ROKU_MOVIES = "ROKU_MOVIES"
    CC_MOVIES = "CC_MOVIES"
    TVANDROID = "TVANDROID"
    ANDROID_TV = "ANDROID_TV"
    ANDROID_TV_KIDS = "ANDROID_TV_KIDS"
    ANDROID_TV_MOVIES = "ANDROID_TV_MOVIES"
    XBOX = "XBOX"
    XBOXONEGUIDE = "XBOXONEGUIDE"
    CLIENTX = "CLIENTX"
    TVAPPLE = "TVAPPLE"
    TVAPPLE_MOVIES = "TVAPPLE_MOVIES"
    AIRPLAY_MOVIES = "AIRPLAY_MOVIES"
    WEB_MUSIC_ANALYTICS = "WEB_MUSIC_ANALYTICS"
    MUSIC_INTEGRATIONS = "MUSIC_INTEGRATIONS"
    WEB_HANGOUTS_MEET = "WEB_HANGOUTS_MEET"
    KAIOS_LAUNCHER = "KAIOS_LAUNCHER"
    WEB_GVP_ADS = "WEB_GVP_ADS"
    ANDROID_GVP_ADS = "ANDROID_GVP_ADS"
    IOS_GVP_ADS = "IOS_GVP_ADS"
    VAST_GVP_ADS = "VAST_GVP_ADS"
    GOOGLE_ASSISTANT = "GOOGLE_ASSISTANT"
    GOOGLE_LIST_RECS = "GOOGLE_LIST_RECS"
    GOOGLE_MEDIA_ACTIONS = "GOOGLE_MEDIA_ACTIONS"
    MEDIA_CONNECT_FRONTEND = "MEDIA_CONNECT_FRONTEND"
    GOOGLE_TV = "GOOGLE_TV"

    def visit(
        self,
        unknown_interface: typing.Callable[[], T_Result],
        web: typing.Callable[[], T_Result],
        web_gaming: typing.Callable[[], T_Result],
        web_music: typing.Callable[[], T_Result],
        web_music_embedded_player: typing.Callable[[], T_Result],
        web_remix: typing.Callable[[], T_Result],
        web_experiments: typing.Callable[[], T_Result],
        web_movies: typing.Callable[[], T_Result],
        web_heroes: typing.Callable[[], T_Result],
        web_creator: typing.Callable[[], T_Result],
        web_live_streaming: typing.Callable[[], T_Result],
        web_kids: typing.Callable[[], T_Result],
        web_internal_analytics: typing.Callable[[], T_Result],
        web_parent_tools: typing.Callable[[], T_Result],
        web_phone_verification: typing.Callable[[], T_Result],
        web_shopping_extension: typing.Callable[[], T_Result],
        web_embedded_player: typing.Callable[[], T_Result],
        web_effect_maker: typing.Callable[[], T_Result],
        web_unplugged: typing.Callable[[], T_Result],
        web_unplugged_onboarding: typing.Callable[[], T_Result],
        web_unplugged_ops: typing.Callable[[], T_Result],
        web_unplugged_public: typing.Callable[[], T_Result],
        mweb: typing.Callable[[], T_Result],
        mweb_tier2: typing.Callable[[], T_Result],
        android: typing.Callable[[], T_Result],
        android_casual: typing.Callable[[], T_Result],
        android_creator: typing.Callable[[], T_Result],
        android_gaming: typing.Callable[[], T_Result],
        android_kids: typing.Callable[[], T_Result],
        android_instant: typing.Callable[[], T_Result],
        android_music: typing.Callable[[], T_Result],
        android_testsuite: typing.Callable[[], T_Result],
        android_unplugged: typing.Callable[[], T_Result],
        android_vr: typing.Callable[[], T_Result],
        android_witness: typing.Callable[[], T_Result],
        android_sports: typing.Callable[[], T_Result],
        android_lite: typing.Callable[[], T_Result],
        android_movies: typing.Callable[[], T_Result],
        android_embedded_player: typing.Callable[[], T_Result],
        android_producer: typing.Callable[[], T_Result],
        iosapple: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        ios_creator: typing.Callable[[], T_Result],
        ios_director: typing.Callable[[], T_Result],
        ios_gaming: typing.Callable[[], T_Result],
        ios_instant: typing.Callable[[], T_Result],
        ios_kids: typing.Callable[[], T_Result],
        ios_live_creation_extension: typing.Callable[[], T_Result],
        ios_messages_extension: typing.Callable[[], T_Result],
        ios_music: typing.Callable[[], T_Result],
        ios_tabloid: typing.Callable[[], T_Result],
        ios_unplugged: typing.Callable[[], T_Result],
        ios_witness: typing.Callable[[], T_Result],
        ios_sports: typing.Callable[[], T_Result],
        ios_embedded_player: typing.Callable[[], T_Result],
        ios_movies: typing.Callable[[], T_Result],
        ios_pilot_studio: typing.Callable[[], T_Result],
        ios_uptime: typing.Callable[[], T_Result],
        ios_producer: typing.Callable[[], T_Result],
        otherapp: typing.Callable[[], T_Result],
        tvhtml5: typing.Callable[[], T_Result],
        tvhtml5audio: typing.Callable[[], T_Result],
        tvhtml5cast: typing.Callable[[], T_Result],
        tvhtml5kids: typing.Callable[[], T_Result],
        tvhtml5for_kids: typing.Callable[[], T_Result],
        tvhtml5movies: typing.Callable[[], T_Result],
        tvhtml5simply: typing.Callable[[], T_Result],
        tvhtml5simply_embedded_player: typing.Callable[[], T_Result],
        tvhtml5unplugged: typing.Callable[[], T_Result],
        tvhtml5vr: typing.Callable[[], T_Result],
        tvhtml5yongle: typing.Callable[[], T_Result],
        tvlite: typing.Callable[[], T_Result],
        tv_unplugged_cast: typing.Callable[[], T_Result],
        tv_unplugged_android: typing.Callable[[], T_Result],
        xl: typing.Callable[[], T_Result],
        roku_movies: typing.Callable[[], T_Result],
        cc_movies: typing.Callable[[], T_Result],
        tvandroid: typing.Callable[[], T_Result],
        android_tv: typing.Callable[[], T_Result],
        android_tv_kids: typing.Callable[[], T_Result],
        android_tv_movies: typing.Callable[[], T_Result],
        xbox: typing.Callable[[], T_Result],
        xboxoneguide: typing.Callable[[], T_Result],
        clientx: typing.Callable[[], T_Result],
        tvapple: typing.Callable[[], T_Result],
        tvapple_movies: typing.Callable[[], T_Result],
        airplay_movies: typing.Callable[[], T_Result],
        web_music_analytics: typing.Callable[[], T_Result],
        music_integrations: typing.Callable[[], T_Result],
        web_hangouts_meet: typing.Callable[[], T_Result],
        kaios_launcher: typing.Callable[[], T_Result],
        web_gvp_ads: typing.Callable[[], T_Result],
        android_gvp_ads: typing.Callable[[], T_Result],
        ios_gvp_ads: typing.Callable[[], T_Result],
        vast_gvp_ads: typing.Callable[[], T_Result],
        google_assistant: typing.Callable[[], T_Result],
        google_list_recs: typing.Callable[[], T_Result],
        google_media_actions: typing.Callable[[], T_Result],
        media_connect_frontend: typing.Callable[[], T_Result],
        google_tv: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.UNKNOWN_INTERFACE:
            return unknown_interface()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB:
            return web()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_GAMING:
            return web_gaming()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_MUSIC:
            return web_music()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_MUSIC_EMBEDDED_PLAYER:
            return web_music_embedded_player()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_REMIX:
            return web_remix()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_EXPERIMENTS:
            return web_experiments()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_MOVIES:
            return web_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_HEROES:
            return web_heroes()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_CREATOR:
            return web_creator()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_LIVE_STREAMING:
            return web_live_streaming()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_KIDS:
            return web_kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_INTERNAL_ANALYTICS:
            return web_internal_analytics()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_PARENT_TOOLS:
            return web_parent_tools()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_PHONE_VERIFICATION:
            return web_phone_verification()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_SHOPPING_EXTENSION:
            return web_shopping_extension()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_EMBEDDED_PLAYER:
            return web_embedded_player()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_EFFECT_MAKER:
            return web_effect_maker()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_UNPLUGGED:
            return web_unplugged()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_UNPLUGGED_ONBOARDING:
            return web_unplugged_onboarding()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_UNPLUGGED_OPS:
            return web_unplugged_ops()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_UNPLUGGED_PUBLIC:
            return web_unplugged_public()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.MWEB:
            return mweb()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.MWEB_TIER2:
            return mweb_tier2()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID:
            return android()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_CASUAL:
            return android_casual()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_CREATOR:
            return android_creator()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_GAMING:
            return android_gaming()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_KIDS:
            return android_kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_INSTANT:
            return android_instant()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_MUSIC:
            return android_music()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_TESTSUITE:
            return android_testsuite()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_UNPLUGGED:
            return android_unplugged()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_VR:
            return android_vr()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_WITNESS:
            return android_witness()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_SPORTS:
            return android_sports()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_LITE:
            return android_lite()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_MOVIES:
            return android_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_EMBEDDED_PLAYER:
            return android_embedded_player()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_PRODUCER:
            return android_producer()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOSAPPLE:
            return iosapple()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS:
            return ios()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_CREATOR:
            return ios_creator()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_DIRECTOR:
            return ios_director()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_GAMING:
            return ios_gaming()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_INSTANT:
            return ios_instant()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_KIDS:
            return ios_kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_LIVE_CREATION_EXTENSION:
            return ios_live_creation_extension()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_MESSAGES_EXTENSION:
            return ios_messages_extension()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_MUSIC:
            return ios_music()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_TABLOID:
            return ios_tabloid()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_UNPLUGGED:
            return ios_unplugged()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_WITNESS:
            return ios_witness()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_SPORTS:
            return ios_sports()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_EMBEDDED_PLAYER:
            return ios_embedded_player()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_MOVIES:
            return ios_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_PILOT_STUDIO:
            return ios_pilot_studio()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_UPTIME:
            return ios_uptime()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_PRODUCER:
            return ios_producer()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.OTHERAPP:
            return otherapp()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5:
            return tvhtml5()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5AUDIO:
            return tvhtml5audio()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5CAST:
            return tvhtml5cast()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5KIDS:
            return tvhtml5kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5FOR_KIDS:
            return tvhtml5for_kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5MOVIES:
            return tvhtml5movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5SIMPLY:
            return tvhtml5simply()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5SIMPLY_EMBEDDED_PLAYER:
            return tvhtml5simply_embedded_player()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5UNPLUGGED:
            return tvhtml5unplugged()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5VR:
            return tvhtml5vr()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVHTML5YONGLE:
            return tvhtml5yongle()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVLITE:
            return tvlite()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TV_UNPLUGGED_CAST:
            return tv_unplugged_cast()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TV_UNPLUGGED_ANDROID:
            return tv_unplugged_android()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.XL:
            return xl()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ROKU_MOVIES:
            return roku_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.CC_MOVIES:
            return cc_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVANDROID:
            return tvandroid()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_TV:
            return android_tv()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_TV_KIDS:
            return android_tv_kids()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_TV_MOVIES:
            return android_tv_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.XBOX:
            return xbox()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.XBOXONEGUIDE:
            return xboxoneguide()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.CLIENTX:
            return clientx()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVAPPLE:
            return tvapple()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.TVAPPLE_MOVIES:
            return tvapple_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.AIRPLAY_MOVIES:
            return airplay_movies()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_MUSIC_ANALYTICS:
            return web_music_analytics()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.MUSIC_INTEGRATIONS:
            return music_integrations()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_HANGOUTS_MEET:
            return web_hangouts_meet()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.KAIOS_LAUNCHER:
            return kaios_launcher()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.WEB_GVP_ADS:
            return web_gvp_ads()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.ANDROID_GVP_ADS:
            return android_gvp_ads()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.IOS_GVP_ADS:
            return ios_gvp_ads()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.VAST_GVP_ADS:
            return vast_gvp_ads()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.GOOGLE_ASSISTANT:
            return google_assistant()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.GOOGLE_LIST_RECS:
            return google_list_recs()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.GOOGLE_MEDIA_ACTIONS:
            return google_media_actions()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.MEDIA_CONNECT_FRONTEND:
            return media_connect_frontend()
        if self is YoutubeCommentsClusteringMiniStanzaCreationDevice.GOOGLE_TV:
            return google_tv()
