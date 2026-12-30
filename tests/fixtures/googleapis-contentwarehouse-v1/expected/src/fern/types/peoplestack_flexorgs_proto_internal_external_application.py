

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PeoplestackFlexorgsProtoInternalExternalApplication(enum.StrEnum):
    """
    All evaluations are done within the context of a given application, e.g., "Gmail" and should not be reused in other apps.
    """

    UNKNOWN_APPLICATION = "UNKNOWN_APPLICATION"
    GPLUS = "GPLUS"
    GPLUS_WEB = "GPLUS_WEB"
    GPLUS_ARES_FEATURE_PROVIDER = "GPLUS_ARES_FEATURE_PROVIDER"
    GPLUS_PHOTOS = "GPLUS_PHOTOS"
    GPLUS_HANGOUT = "GPLUS_HANGOUT"
    GPLUS_EVENTS = "GPLUS_EVENTS"
    GPLUS_SQUARES = "GPLUS_SQUARES"
    GPLUS_NOTIFICATIONS = "GPLUS_NOTIFICATIONS"
    GPLUS_GAMES = "GPLUS_GAMES"
    GPLUS_WHATS_HOT = "GPLUS_WHATS_HOT"
    GPLUS_LOCAL = "GPLUS_LOCAL"
    GPLUS_PLUS_PAGES = "GPLUS_PLUS_PAGES"
    GPLUS_PLUS_PAGES_RSS = "GPLUS_PLUS_PAGES_RSS"
    GPLUS_PROFILE = "GPLUS_PROFILE"
    GPLUS_FIND_PEOPLE = "GPLUS_FIND_PEOPLE"
    GPLUS_PHOTO_EDITOR = "GPLUS_PHOTO_EDITOR"
    GPLUS_SOCIALCAST = "GPLUS_SOCIALCAST"
    GPLUS_INTERACTION_EVENTS = "GPLUS_INTERACTION_EVENTS"
    GPLUS_ENTITY_TRANSFER = "GPLUS_ENTITY_TRANSFER"
    GPLUS_LIS = "GPLUS_LIS"
    GPLUS_DRAWBRIDGE = "GPLUS_DRAWBRIDGE"
    GPLUS_DASHER = "GPLUS_DASHER"
    GPLUS_DASHER_TAKEOUT = "GPLUS_DASHER_TAKEOUT"
    PAISA_MERCHANT_CONSOLE = "PAISA_MERCHANT_CONSOLE"
    GEO_DATA_UPLOAD_STAGING = "GEO_DATA_UPLOAD_STAGING"
    GEO_DATA_UPLOAD = "GEO_DATA_UPLOAD"
    GOOGLE_PLAY_SERVICES = "GOOGLE_PLAY_SERVICES"
    GOOGLE_SETTINGS = "GOOGLE_SETTINGS"
    THIRD_PARTY = "THIRD_PARTY"
    PICASA_PHOTOS = "PICASA_PHOTOS"
    GMAIL_HANGOUT = "GMAIL_HANGOUT"
    FOUNTAIN = "FOUNTAIN"
    FOUNTAIN_YOUTUBE = "FOUNTAIN_YOUTUBE"
    YOUTUBE_LEGACY_COMMENT_MIGRATION = "YOUTUBE_LEGACY_COMMENT_MIGRATION"
    FOUNTAIN_YOUTUBE_DISCUSS = "FOUNTAIN_YOUTUBE_DISCUSS"
    FOUNTAIN_YOUTUBE_MESSAGES = "FOUNTAIN_YOUTUBE_MESSAGES"
    YOUTUBE_AUTOSHARES = "YOUTUBE_AUTOSHARES"
    FOUNTAIN_YOUTUBE_LEGACY_GDATA = "FOUNTAIN_YOUTUBE_LEGACY_GDATA"
    YOUTUBE_CHOWN_PIPELINE = "YOUTUBE_CHOWN_PIPELINE"
    FOUNTAIN_YOUTUBE_ACTIVITY_LOG = "FOUNTAIN_YOUTUBE_ACTIVITY_LOG"
    FOUNTAIN_YOUTUBE_ADMIN = "FOUNTAIN_YOUTUBE_ADMIN"
    YOUTUBE_HELD_COMMENT_EXPIRY = "YOUTUBE_HELD_COMMENT_EXPIRY"
    ONEMARKET_CALENDAR = "ONEMARKET_CALENDAR"
    FOCUS_FRONTEND = "FOCUS_FRONTEND"
    URL_SHAREBOX = "URL_SHAREBOX"
    READER = "READER"
    GOOGLE_MAIL = "GOOGLE_MAIL"
    PLUS_SHARE = "PLUS_SHARE"
    YOUTUBE = "YOUTUBE"
    CHECKIN = "CHECKIN"
    FRAMES = "FRAMES"
    PHOTOS_CHROMEAPP = "PHOTOS_CHROMEAPP"
    MOBILE_BASIC = "MOBILE_BASIC"
    GLASSWARE = "GLASSWARE"
    GAMES = "GAMES"
    THIRD_PARTY_STREAM_EVERYWHERE_SINGLE_POST_WIDGET = "THIRD_PARTY_STREAM_EVERYWHERE_SINGLE_POST_WIDGET"
    PLAY_STORE = "PLAY_STORE"
    GMAIL_INBOX_POSTS = "GMAIL_INBOX_POSTS"
    GMAIL_RECENT_POSTS = "GMAIL_RECENT_POSTS"
    SIDECAR = "SIDECAR"
    GOOGLE_QUICK_SEARCH_BOX = "GOOGLE_QUICK_SEARCH_BOX"
    WALLET = "WALLET"
    FRAMELESS_SHAREBOX = "FRAMELESS_SHAREBOX"
    YOUTUBE_CAPTURE = "YOUTUBE_CAPTURE"
    YOUTUBE_WATCH_PAGE_SHARE = "YOUTUBE_WATCH_PAGE_SHARE"
    YOUTUBE_REACTR = "YOUTUBE_REACTR"
    YOUTUBE_MANGO = "YOUTUBE_MANGO"
    YOUTUBE_REACTR_TAKEOUT = "YOUTUBE_REACTR_TAKEOUT"
    YOUTUBE_COMMENTS_NOTIFICATION = "YOUTUBE_COMMENTS_NOTIFICATION"
    YOUTUBE_COMMENTS_TIMED = "YOUTUBE_COMMENTS_TIMED"
    YOUTUBE_COMMENTS_ENGAGEMENT_P13N = "YOUTUBE_COMMENTS_ENGAGEMENT_P13N"
    YOUTUBE_COMMENTS_LEGAL_TAKEOUT = "YOUTUBE_COMMENTS_LEGAL_TAKEOUT"
    YOUTUBE_COMMENTS_INDEXING = "YOUTUBE_COMMENTS_INDEXING"
    YOUTUBE_COMMENTS_NEWEST_FIRST = "YOUTUBE_COMMENTS_NEWEST_FIRST"
    YOUTUBE_COMMENTS_BACKEND = "YOUTUBE_COMMENTS_BACKEND"
    YOUTUBE_SUBSCRIPTIONS_FEEDS = "YOUTUBE_SUBSCRIPTIONS_FEEDS"
    YOUTUBE_COMMENT_API = "YOUTUBE_COMMENT_API"
    GHUB_COMMENTS = "GHUB_COMMENTS"
    GOOGLE_KEEP = "GOOGLE_KEEP"
    VEGA = "VEGA"
    SOCIAL_REVIEWS = "SOCIAL_REVIEWS"
    PLAY_MOVIES = "PLAY_MOVIES"
    GMAIL = "GMAIL"
    GMAIL_GO = "GMAIL_GO"
    HELPOUTS = "HELPOUTS"
    MAPS = "MAPS"
    MAPS_ENGINE_MOBILE = "MAPS_ENGINE_MOBILE"
    CALENDAR = "CALENDAR"
    PLAY_NEWSSTAND = "PLAY_NEWSSTAND"
    FITNESS = "FITNESS"
    WEAR_HEALTH = "WEAR_HEALTH"
    WEAR_HEALTH_PROVISIONING = "WEAR_HEALTH_PROVISIONING"
    PLAY_BOOKS = "PLAY_BOOKS"
    INSTORE = "INSTORE"
    PLAY_MUSIC = "PLAY_MUSIC"
    GOOGLE_CHROME = "GOOGLE_CHROME"
    LOCATION_FLARE = "LOCATION_FLARE"
    NEWS_WEATHER = "NEWS_WEATHER"
    PROMOTED_POSTS = "PROMOTED_POSTS"
    CLOUD_PRINT = "CLOUD_PRINT"
    CLOUD_DEVICES = "CLOUD_DEVICES"
    CPANEL = "CPANEL"
    DRIVE = "DRIVE"
    CLASSROOM = "CLASSROOM"
    STORIES = "STORIES"
    GOOGLE_ANALYTICS = "GOOGLE_ANALYTICS"
    LOCATION_SAMPLE = "LOCATION_SAMPLE"
    BIGTOP = "BIGTOP"
    GOOGLE_CAST = "GOOGLE_CAST"
    AUTHZEN = "AUTHZEN"
    PARENTS = "PARENTS"
    SEARCH = "SEARCH"
    NEWS = "NEWS"
    DOCS = "DOCS"
    PHOTOS = "PHOTOS"
    PHOTOS_TAKEOUT = "PHOTOS_TAKEOUT"
    PHOTOS_ABUSE = "PHOTOS_ABUSE"
    SIMBA_MOBILE = "SIMBA_MOBILE"
    GOOGLE_JOBS = "GOOGLE_JOBS"
    CLOUD_PLATFORM = "CLOUD_PLATFORM"
    CLOUD_PLATFORM_WEB = "CLOUD_PLATFORM_WEB"
    FIREFOX_BROWSER = "FIREFOX_BROWSER"
    MOVIEMAKER = "MOVIEMAKER"
    MOVIEMAKER_PHOTOS = "MOVIEMAKER_PHOTOS"
    GOOGLE_STARS = "GOOGLE_STARS"
    SNAPSEED = "SNAPSEED"
    BLOGGER = "BLOGGER"
    DEVICE_POLICY = "DEVICE_POLICY"
    DOUBLECLICK_CREATIVE_PREVIEW = "DOUBLECLICK_CREATIVE_PREVIEW"
    UNICORN = "UNICORN"
    ADWORDS_MOBILE = "ADWORDS_MOBILE"
    FAMILY_COMPASS = "FAMILY_COMPASS"
    AUTH_GRANT_CREDENTIAL = "AUTH_GRANT_CREDENTIAL"
    HALLWAY = "HALLWAY"
    FAMILY_CAMERA = "FAMILY_CAMERA"
    ENDER = "ENDER"
    MAPS_VIEWS = "MAPS_VIEWS"
    TABLESCAPE = "TABLESCAPE"
    TOPAZ = "TOPAZ"
    FIBER = "FIBER"
    ATARI = "ATARI"
    RIDEMATCH = "RIDEMATCH"
    GMONEY = "GMONEY"
    GOOGLE_EXPRESS = "GOOGLE_EXPRESS"
    CONSUMER_PHOTO_EDITOR = "CONSUMER_PHOTO_EDITOR"
    JETSTREAM = "JETSTREAM"
    SOCIAL_SERENDIPITY = "SOCIAL_SERENDIPITY"
    ONE_TODAY = "ONE_TODAY"
    PROFILES = "PROFILES"
    SOCIAL_POLLS = "SOCIAL_POLLS"
    SPACES = "SPACES"
    ADWORDS_EXPRESS = "ADWORDS_EXPRESS"
    IDENTITY = "IDENTITY"
    IDENTITY_FRONTEND_VISUAL_ELEMENTS = "IDENTITY_FRONTEND_VISUAL_ELEMENTS"
    YOUTUBE_BACKSTAGE = "YOUTUBE_BACKSTAGE"
    YOUTUBE_BACKSTAGE_ADMIN = "YOUTUBE_BACKSTAGE_ADMIN"
    YOUTUBE_UNPLUGGED = "YOUTUBE_UNPLUGGED"
    YOUTUBE_MUSIC = "YOUTUBE_MUSIC"
    HUB = "HUB"
    ANDROID_EDU_PROVISIONING = "ANDROID_EDU_PROVISIONING"
    ANDROID_WEAR = "ANDROID_WEAR"
    CHROMECAST = "CHROMECAST"
    ONTHEGO = "ONTHEGO"
    ADSENSE = "ADSENSE"
    PROJECT_FI = "PROJECT_FI"
    JAM = "JAM"
    HUDDLE = "HUDDLE"
    CAR_APP = "CAR_APP"
    TAILORMADE = "TAILORMADE"
    ACTIVITY_LOG = "ACTIVITY_LOG"
    SPACES_ACTIVITY_LOG = "SPACES_ACTIVITY_LOG"
    PHOTOS_ACTIVITY_LOG = "PHOTOS_ACTIVITY_LOG"
    MEMEGEN = "MEMEGEN"
    SOCIETY = "SOCIETY"
    SOCIETY_CHAT = "SOCIETY_CHAT"
    HIGHLIGHT = "HIGHLIGHT"
    YOUTUBE_LIVE = "YOUTUBE_LIVE"
    YOUTUBE_LIVE_ACTIVITY_LOG = "YOUTUBE_LIVE_ACTIVITY_LOG"
    YOUTUBE_LIVE_TAKEOUT = "YOUTUBE_LIVE_TAKEOUT"
    CARDBOARD_CAMERA = "CARDBOARD_CAMERA"
    PLAY_DEVELOPER_CONSOLE = "PLAY_DEVELOPER_CONSOLE"
    MIXX = "MIXX"
    CHROME_REMOTE_DESKTOP = "CHROME_REMOTE_DESKTOP"
    HOT_LANE = "HOT_LANE"
    CONTACTS = "CONTACTS"
    CONTACTSHEET = "CONTACTSHEET"
    HOVERCARD = "HOVERCARD"
    DORY = "DORY"
    SPECTRUM = "SPECTRUM"
    DYNAMITE = "DYNAMITE"
    DASHER_USER_HUB = "DASHER_USER_HUB"
    CULTURAL = "CULTURAL"
    BOOND = "BOOND"
    EXPEDITIONS = "EXPEDITIONS"
    PHOTO_ALBUM_ARCHIVE = "PHOTO_ALBUM_ARCHIVE"
    GAMMAGO = "GAMMAGO"
    FIREBALL = "FIREBALL"
    SUPPLY_CHAIN_CENTRAL = "SUPPLY_CHAIN_CENTRAL"
    PAISA = "PAISA"
    SANDCLOCK = "SANDCLOCK"
    ACCOUNT_SETTINGS_MOBILE = "ACCOUNT_SETTINGS_MOBILE"
    GOOGLE_VOICE = "GOOGLE_VOICE"
    WING_MARKETPLACE = "WING_MARKETPLACE"
    CHIME = "CHIME"
    LIFESCIENCE_FRONTENDS = "LIFESCIENCE_FRONTENDS"
    WYLO_TODAY = "WYLO_TODAY"
    NAKSHA_CONSUMER = "NAKSHA_CONSUMER"
    ENTERPRISE_ENROLLMENT = "ENTERPRISE_ENROLLMENT"
    IMPROV = "IMPROV"
    TRANSLATE = "TRANSLATE"
    SOCIAL_ENGAGE = "SOCIAL_ENGAGE"
    CORPCAM = "CORPCAM"
    ANDROID_CONTACTS = "ANDROID_CONTACTS"
    CURATOR = "CURATOR"
    TRAVEL_BOOKING = "TRAVEL_BOOKING"
    SOCIAL_DISCOVERY = "SOCIAL_DISCOVERY"
    GPOST = "GPOST"
    PAIDTASKS = "PAIDTASKS"
    PRIMER = "PRIMER"
    LOCAL_DISCOVERY = "LOCAL_DISCOVERY"
    BASELINE = "BASELINE"
    QUARTZ = "QUARTZ"
    DPANEL = "DPANEL"
    TRIPS = "TRIPS"
    HOME_SERVICES = "HOME_SERVICES"
    SOCIALGOOD = "SOCIALGOOD"
    LOUPE = "LOUPE"
    UGC_LIVE_COMMENTS = "UGC_LIVE_COMMENTS"
    FAMILY_LINK = "FAMILY_LINK"
    G3DOC = "G3DOC"
    MOMA = "MOMA"
    DASHER_ADMIN_CONSOLE = "DASHER_ADMIN_CONSOLE"
    DASHER_COMMERCE_CONSOLE = "DASHER_COMMERCE_CONSOLE"
    TRAVEL_VACATIONS = "TRAVEL_VACATIONS"
    TRENDS = "TRENDS"
    TASKS = "TASKS"
    VIMES = "VIMES"
    SECURITY_EVENT_MANAGER = "SECURITY_EVENT_MANAGER"
    VR_EVA = "VR_EVA"
    MINDSEARCH = "MINDSEARCH"
    MINDSEARCH_ADMIN = "MINDSEARCH_ADMIN"
    ANDROID_AUTO = "ANDROID_AUTO"
    CLOUDCAST_TEXTCHAT = "CLOUDCAST_TEXTCHAT"
    APPS_ASSISTANT_OVERLAY = "APPS_ASSISTANT_OVERLAY"
    SEARCH_CONSOLE = "SEARCH_CONSOLE"
    CHROME_WEB_STORE = "CHROME_WEB_STORE"
    SAVE = "SAVE"
    FOOD_ORDERING = "FOOD_ORDERING"
    SOCIAL_RECOVERY = "SOCIAL_RECOVERY"
    ANDROID_ONBOARD_WEB = "ANDROID_ONBOARD_WEB"
    WEAR_HOME = "WEAR_HOME"
    FACT_CHECK_EXPLORER = "FACT_CHECK_EXPLORER"
    ALLO = "ALLO"
    FAMILY_LINK_HELPER = "FAMILY_LINK_HELPER"
    PROXY_GAL_PROVIDER = "PROXY_GAL_PROVIDER"
    ONEGOOGLE = "ONEGOOGLE"
    ONEGOOGLE_ASYNC = "ONEGOOGLE_ASYNC"
    WICKED = "WICKED"
    SHEETS = "SHEETS"
    SLIDES = "SLIDES"
    ASSISTANT_EXPLORE_WEB = "ASSISTANT_EXPLORE_WEB"
    ASSISTANT_SETTINGS_WEB_UI = "ASSISTANT_SETTINGS_WEB_UI"
    ANDROID_DIALER = "ANDROID_DIALER"
    KLOPFKLOPF = "KLOPFKLOPF"
    LAGEPLAN = "LAGEPLAN"
    SCIENCE_JOURNAL = "SCIENCE_JOURNAL"
    HIRE = "HIRE"
    ZANDRIA = "ZANDRIA"
    DASHER_RESELLER_FRONTEND = "DASHER_RESELLER_FRONTEND"
    ZOOMSIGHTS = "ZOOMSIGHTS"
    UGC_LIVE_COMMENTS_TAKEOUT = "UGC_LIVE_COMMENTS_TAKEOUT"
    GUARDIAN = "GUARDIAN"
    GUARDIAN_CORP = "GUARDIAN_CORP"
    GOOGLE_MY_BUSINESS = "GOOGLE_MY_BUSINESS"
    PRESTO_ALP = "PRESTO_ALP"
    PRESTO_FE = "PRESTO_FE"
    KIDS_HOME = "KIDS_HOME"
    OPA = "OPA"
    SUBSCRIBEWITHGOOGLE_CLIENT = "SUBSCRIBEWITHGOOGLE_CLIENT"
    REVEAL = "REVEAL"
    ANDROID_NATIVE_ONBOARDING = "ANDROID_NATIVE_ONBOARDING"
    AMP_ACTIONS = "AMP_ACTIONS"
    SPOT = "SPOT"
    MEDICAL_SCRIBE = "MEDICAL_SCRIBE"
    MEDICAL_SCRIBE_TASKING = "MEDICAL_SCRIBE_TASKING"
    DASHER_RULES_FRONTEND = "DASHER_RULES_FRONTEND"
    ANDROID_TV_LAUNCHERX = "ANDROID_TV_LAUNCHERX"
    ANDROID_TV_SETUP_WIZARD = "ANDROID_TV_SETUP_WIZARD"
    SOS_LIVE_COMMENTS = "SOS_LIVE_COMMENTS"
    GMAIL_LOCKER_UI = "GMAIL_LOCKER_UI"
    POLYGLOT = "POLYGLOT"
    PLX = "PLX"
    GROUPS_UI = "GROUPS_UI"
    MSV = "MSV"
    WOLVERINE = "WOLVERINE"
    MIC = "MIC"
    FORMS = "FORMS"
    ARCORE = "ARCORE"
    ANDROID_EMERGENCY = "ANDROID_EMERGENCY"
    LENSLET = "LENSLET"
    MEDICAL_LABELING = "MEDICAL_LABELING"
    G_SUITE_ADD_ONS = "G_SUITE_ADD_ONS"
    LOCATION_HISTORY_CONSENT_ANDROID_LIBRARY = "LOCATION_HISTORY_CONSENT_ANDROID_LIBRARY"
    PAYMENTS_WEB5 = "PAYMENTS_WEB_5"
    APPS_PLATFORM_CONSOLE = "APPS_PLATFORM_CONSOLE"
    INTROSPECT = "INTROSPECT"
    NGA = "NGA"
    SUPPLY_CHAIN_HW_CHP2 = "SUPPLY_CHAIN_HW_CHP2"
    DUC_COMPANION = "DUC_COMPANION"
    AUTOMON = "AUTOMON"
    TV_LIVE_COMMENTS = "TV_LIVE_COMMENTS"
    GUP_PEEPS = "GUP_PEEPS"
    FOCUS_SYNC_ADAPTER_V1 = "FOCUS_SYNC_ADAPTER_V1"
    NOVA = "NOVA"
    NOVA_STAGING = "NOVA_STAGING"
    DASHER_DATA_CLASSIFICATION_FRONTEND = "DASHER_DATA_CLASSIFICATION_FRONTEND"
    GOOGLE_ADMIN = "GOOGLE_ADMIN"
    MESSAGE_PROCESSOR = "MESSAGE_PROCESSOR"
    EMAIL_PROCESSOR = "EMAIL_PROCESSOR"
    ENGAGE_PIPELINE = "ENGAGE_PIPELINE"
    AUTO_DOC_PROBER = "AUTO_DOC_PROBER"
    DOC_PROBER = "DOC_PROBER"
    FRAMES_DELETE_SYNC = "FRAMES_DELETE_SYNC"
    EMBEDS_MIGRATION = "EMBEDS_MIGRATION"
    SOCIAL_REVIEWS_SYNC = "SOCIAL_REVIEWS_SYNC"
    GUNS = "GUNS"
    POSTBOX_ONEOFF = "POSTBOX_ONEOFF"
    PLUS_API_ONEOFF = "PLUS_API_ONEOFF"
    STANZA_ACTIVITY_POST_DELETE_SYNC = "STANZA_ACTIVITY_POST_DELETE_SYNC"
    GRAPH_PROBER = "GRAPH_PROBER"
    STANZA_PERIODIC = "STANZA_PERIODIC"
    MADISON_PERIODIC = "MADISON_PERIODIC"
    PAPYRUS_PERIODIC = "PAPYRUS_PERIODIC"
    PHOTOS_BACKEND = "PHOTOS_BACKEND"
    REDBOX_BACKEND = "REDBOX_BACKEND"
    PHOTOS_FIFE = "PHOTOS_FIFE"
    ABUSEIAM = "ABUSEIAM"
    ARES = "ARES"
    STREAM_INDEXING = "STREAM_INDEXING"
    STANZA_INDEXING = "STANZA_INDEXING"
    STANZA = "STANZA"
    STANZA_MOONSHINE_INDEXING = "STANZA_MOONSHINE_INDEXING"
    STREAM_ACTIONS = "STREAM_ACTIONS"
    STREAM_CONFIG = "STREAM_CONFIG"
    STREAM_SERVICE = "STREAM_SERVICE"
    STREAM_DELETE = "STREAM_DELETE"
    KWYJIBO = "KWYJIBO"
    STANZA_TEST = "STANZA_TEST"
    TEST_APPLICATION = "TEST_APPLICATION"
    SOCIAL_ANNOTATION_SERVICE = "SOCIAL_ANNOTATION_SERVICE"
    ANNOTATION_SERVICE_STANZA_LISTENER = "ANNOTATION_SERVICE_STANZA_LISTENER"
    SBE_PLAYGROUND = "SBE_PLAYGROUND"
    EXPO = "EXPO"
    ANDROID_VR_HOME = "ANDROID_VR_HOME"
    YOUTUBE_BLARNEY_STONE = "YOUTUBE_BLARNEY_STONE"
    SOCIAL_EVENTS = "SOCIAL_EVENTS"
    EMERGENCY_ASSIST = "EMERGENCY_ASSIST"
    ADS_INTEGRITY_ENFORCER = "ADS_INTEGRITY_ENFORCER"
    ADS_INTEGRITY_ENFORCEMENT_MANAGER = "ADS_INTEGRITY_ENFORCEMENT_MANAGER"
    ADS_INTEGRITY_EXPLORER = "ADS_INTEGRITY_EXPLORER"
    ADS_INTEGRITY_REVIEWER = "ADS_INTEGRITY_REVIEWER"
    GPLUS_COLLEXION_PIPELINE = "GPLUS_COLLEXION_PIPELINE"
    GPLUS_OFFLINE = "GPLUS_OFFLINE"
    PAPYRUS = "PAPYRUS"
    YOUTUBE_ADMIN = "YOUTUBE_ADMIN"
    YOUTUBE_ADMIN_REVIEW_QUEUE_PACING = "YOUTUBE_ADMIN_REVIEW_QUEUE_PACING"
    YOUTUBE_TNS_VERTICAL_MANAGER = "YOUTUBE_TNS_VERTICAL_MANAGER"
    YOUTUBE_DECIDER = "YOUTUBE_DECIDER"
    YOUTUBE_TNS_ACTION = "YOUTUBE_TNS_ACTION"
    YOUTUBE_EXTERNAL_LINKS = "YOUTUBE_EXTERNAL_LINKS"
    FOCUS_BACKEND_BATCH = "FOCUS_BACKEND_BATCH"
    TEAMSPACES = "TEAMSPACES"
    ASSISTANT_OPA = "ASSISTANT_OPA"
    TRASNLATION_MEMORY_MANAGER = "TRASNLATION_MEMORY_MANAGER"
    THREADIT = "THREADIT"
    RESOURCE_SYMPHONY = "RESOURCE_SYMPHONY"
    L10N_INFRA_SHARED = "L10N_INFRA_SHARED"
    WORK_TRACKER = "WORK_TRACKER"
    ARIANE = "ARIANE"
    COLAB_INTERNAL = "COLAB_INTERNAL"
    COLAB_EXTERNAL = "COLAB_EXTERNAL"
    TALENT_GROW = "TALENT_GROW"
    ROCKET_LABS = "ROCKET_LABS"
    MY_GOOGLE_FAMILIES = "MY_GOOGLE_FAMILIES"
    DATA_STUDIO = "DATA_STUDIO"
    LEGAL_CONTRACTS = "LEGAL_CONTRACTS"
    BRIEF = "BRIEF"
    HARDWARE_MFG_DATA_VENUS = "HARDWARE_MFG_DATA_VENUS"
    BETTERBUG = "BETTERBUG"
    DCMS = "DCMS"
    PLAY_BOOKS_PUBENG = "PLAY_BOOKS_PUBENG"
    YAQS = "YAQS"
    PROSPER = "PROSPER"
    CAMPAIGN_AUTOMATION_TOOL = "CAMPAIGN_AUTOMATION_TOOL"
    HIRING = "HIRING"
    DATACENTER_SOFTWARE = "DATACENTER_SOFTWARE"
    MARKETING_WORKFLOWS = "MARKETING_WORKFLOWS"
    YOUTUBE_PARENT_TOOLS = "YOUTUBE_PARENT_TOOLS"
    RELIABILITY_INSIGHTS_PST = "RELIABILITY_INSIGHTS_PST"
    CUSTOMER_CARE_PORTAL = "CUSTOMER_CARE_PORTAL"
    FUSION = "FUSION"
    PRODUCTION2020UIE = "PRODUCTION2020_UIE"
    SPEAKEASY = "SPEAKEASY"
    GPAY_RELEASE_OPS = "GPAY_RELEASE_OPS"
    SKILLSSTACK = "SKILLSSTACK"
    WHOSTORY = "WHOSTORY"
    BETTANY = "BETTANY"
    BASECAMP = "BASECAMP"
    CULTURE_EVENTS_CALENDAR = "CULTURE_EVENTS_CALENDAR"
    DATABRIDGE_CONSOLE = "DATABRIDGE_CONSOLE"
    COMMSTAR = "COMMSTAR"
    CDDB = "CDDB"
    MONOSPACE = "MONOSPACE"
    MY_ACCOUNT = "MY_ACCOUNT"
    NUDGEIT_CAMPAIGN_MANAGER = "NUDGEIT_CAMPAIGN_MANAGER"
    DECS = "DECS"
    GSOX_MOCHI = "GSOX_MOCHI"
    PMW_TI = "PMW_TI"
    ACCESSIBILITY_TRACKER = "ACCESSIBILITY_TRACKER"
    DUCKIEWEB = "DUCKIEWEB"
    MATTERSPACE = "MATTERSPACE"
    WAYMO_TRIAGE_TOOLING = "WAYMO_TRIAGE_TOOLING"
    TWENTYPERCENT_JOBPOSTINGS = "TWENTYPERCENT_JOBPOSTINGS"
    ENGAGEMENTS = "ENGAGEMENTS"
    CLOUDCONNECT = "CLOUDCONNECT"
    PERSONAL_AGENT = "PERSONAL_AGENT"
    MOBILE_HARNESS = "MOBILE_HARNESS"
    LOOKER_STUDIO_PRO = "LOOKER_STUDIO_PRO"
    SUPPORT_CLASSIFICATION_UI = "SUPPORT_CLASSIFICATION_UI"
    NOTEBOOKLM = "NOTEBOOKLM"
    ZOMBIE_CLOUD = "ZOMBIE_CLOUD"
    RELATIONSHIPS = "RELATIONSHIPS"
    APPS_WORKFLOW = "APPS_WORKFLOW"
    DEPRECATED_QUICKSTART_FLUME = "DEPRECATED_QUICKSTART_FLUME"
    DUO_CLIENT = "DUO_CLIENT"
    ALBERT = "ALBERT"
    PEOPLE_PLAYGROUND = "PEOPLE_PLAYGROUND"
    GPLUS_POST_RECOMMENDER = "GPLUS_POST_RECOMMENDER"
    IMAGES = "IMAGES"
    GOOGLE_STORE = "GOOGLE_STORE"
    GCONNECT_MUSTARD = "GCONNECT_MUSTARD"
    MADDEN = "MADDEN"
    MOBDOG = "MOBDOG"
    GBOARD = "GBOARD"
    RECORDER = "RECORDER"
    UNMAPPED_LEGACY_GPLUS_SOURCE = "UNMAPPED_LEGACY_GPLUS_SOURCE"
    PODIUM = "PODIUM"
    GSA_FUSE = "GSA_FUSE"
    HONEYPHISH = "HONEYPHISH"
    SOCIAL_ANNOTATION_SERVICE_BACKFILL = "SOCIAL_ANNOTATION_SERVICE_BACKFILL"
    CONTACT_HR = "CONTACT_HR"
    PAISA_WANDER = "PAISA_WANDER"
    NEXTGENRETAIL_SELF_ORDER = "NEXTGENRETAIL_SELF_ORDER"
    UNSET_APPLICATION = "UNSET_APPLICATION"
    UNKNOWN_FIRST_PARTY_APPLICATION = "UNKNOWN_FIRST_PARTY_APPLICATION"
    WABEL = "WABEL"
    VIDEO_HANGOUT = "VIDEO_HANGOUT"
    VIDEO_HANGOUT_LITE = "VIDEO_HANGOUT_LITE"
    VIDEO_HANGOUT_GVC = "VIDEO_HANGOUT_GVC"
    VIDEO_HANGOUT_PRESENT = "VIDEO_HANGOUT_PRESENT"
    VIDEO_HANGOUT_HOA = "VIDEO_HANGOUT_HOA"
    VIDEO_HANGOUT_TEE = "VIDEO_HANGOUT_TEE"
    VIDEO_HANGOUT_SDK = "VIDEO_HANGOUT_SDK"
    VIDEO_HANGOUT_ENVOY = "VIDEO_HANGOUT_ENVOY"
    BABEL = "BABEL"
    BABEL_NOVA = "BABEL_NOVA"
    WABEL_MEDIACALL = "WABEL_MEDIACALL"
    HANGOUT_START_PAGE = "HANGOUT_START_PAGE"
    EXPRESS_LANE = "EXPRESS_LANE"
    MEETINGS_ANDROID = "MEETINGS_ANDROID"
    EXPRESS_LANE_BOQ = "EXPRESS_LANE_BOQ"
    RTC_FLEET_MGMT = "RTC_FLEET_MGMT"
    STAX = "STAX"
    RIGEL = "RIGEL"
    PHOTOS_SCANNER = "PHOTOS_SCANNER"
    PHOTOS_LIBRARY_API = "PHOTOS_LIBRARY_API"
    PHOTOS_PARTNER_API = "PHOTOS_PARTNER_API"
    VAULT = "VAULT"
    PROF = "PROF"
    TOTAL = "TOTAL"
    TOTAL_ZERO_PARTY = "TOTAL_ZERO_PARTY"
    TOTAL_FIRST_PARTY = "TOTAL_FIRST_PARTY"
    TOTAL_THIRD_PARTY = "TOTAL_THIRD_PARTY"
    TOTAL_INTERNAL = "TOTAL_INTERNAL"
    TOTAL_UNKNOWN = "TOTAL_UNKNOWN"
    TOTAL_MINUS_YOUTUBE = "TOTAL_MINUS_YOUTUBE"
    TOTAL_FIRST_PARTY_WITH_PRIMARY_INTENT_TO_SHARE_TO_GPLUS = "TOTAL_FIRST_PARTY_WITH_PRIMARY_INTENT_TO_SHARE_TO_GPLUS"
    TOTAL_FIRST_PARTY_WITH_SECONDARY_INTENT_TO_SHARE_TO_GPLUS = (
        "TOTAL_FIRST_PARTY_WITH_SECONDARY_INTENT_TO_SHARE_TO_GPLUS"
    )
    TOTAL_GPLUS = "TOTAL_GPLUS"
    TOTAL_SOCIAL_APPS = "TOTAL_SOCIAL_APPS"
    CROWD_COMPUTE = "CROWD_COMPUTE"
    KHAZANA = "KHAZANA"
    LIGHTER_GMM = "LIGHTER_GMM"
    LIGHTER_GMB = "LIGHTER_GMB"
    MYACTIVITY = "MYACTIVITY"
    BLOG_COMPASS = "BLOG_COMPASS"
    CONCORD = "CONCORD"
    NAVSTAR = "NAVSTAR"
    SETTINGS_INTELLIGENCE = "SETTINGS_INTELLIGENCE"
    TOPAZ_TEAMS = "TOPAZ_TEAMS"
    GEMAGENT = "GEMAGENT"
    DUMBLEDORE = "DUMBLEDORE"
    GOOGLE_ONE = "GOOGLE_ONE"
    NBU_GCONNECT_KIMCHI = "NBU_GCONNECT_KIMCHI"
    FASTDASH = "FASTDASH"
    AQUARIUS_LAPIS = "AQUARIUS_LAPIS"
    DASHER_REPORTING = "DASHER_REPORTING"
    GCONNECT_PICARD = "GCONNECT_PICARD"
    GOOGLE_JACQUARD = "GOOGLE_JACQUARD"
    GOOGLE_GO = "GOOGLE_GO"
    BUGANIZER = "BUGANIZER"
    DOCOS_MENTIONS = "DOCOS_MENTIONS"
    TRIX_WAFFLE = "TRIX_WAFFLE"
    SHARE_SERVICE = "SHARE_SERVICE"
    ANDROID_SAFETY = "ANDROID_SAFETY"
    CLOUDCAST_TEXTCHAT_TAKEOUT = "CLOUDCAST_TEXTCHAT_TAKEOUT"
    ASSISTANT_GO = "ASSISTANT_GO"
    FLOURISH = "FLOURISH"
    ALECS = "ALECS"
    NANDHI = "NANDHI"
    GOOGLE_RECORDER = "GOOGLE_RECORDER"
    CONTACT_STORE = "CONTACT_STORE"
    PROFILE_CARD = "PROFILE_CARD"
    ESPRESSO = "ESPRESSO"
    PEOPLE_COMPANION = "PEOPLE_COMPANION"
    PHOTOS_GO = "PHOTOS_GO"
    YETI = "YETI"
    BLOOM = "BLOOM"
    FIELD_OFFICER = "FIELD_OFFICER"
    URBAN_MOBILITY = "URBAN_MOBILITY"
    FAMILYCARE = "FAMILYCARE"
    INTUITIVE_PLATFORM = "INTUITIVE_PLATFORM"
    NBU_CRICKET_WORLD_CUP = "NBU_CRICKET_WORLD_CUP"
    INTEGRATION_PLATFORM = "INTEGRATION_PLATFORM"
    CROS_SCALING_STAGING = "CROS_SCALING_STAGING"
    CROS_SCALING_PROD = "CROS_SCALING_PROD"
    ASSISTANT_PROACTIVE_SUGGESTIONS = "ASSISTANT_PROACTIVE_SUGGESTIONS"
    PRIVACY_ONE = "PRIVACY_ONE"
    PAISA_MERCHANT = "PAISA_MERCHANT"
    ASSISTJS = "ASSISTJS"
    TRAVEL_HOTELIER = "TRAVEL_HOTELIER"
    PHOTOS_KINDYGRAM = "PHOTOS_KINDYGRAM"
    ANDROID_MESSAGES = "ANDROID_MESSAGES"
    TRAVEL_HOTEL_EDITOR = "TRAVEL_HOTEL_EDITOR"
    VISTAAR = "VISTAAR"
    VISTAAR_DEV = "VISTAAR_DEV"
    GSUITE_GROWTH = "GSUITE_GROWTH"
    ELDAR = "ELDAR"
    GMB_ANDROID = "GMB_ANDROID"
    SHOPPING_LIST = "SHOPPING_LIST"
    EARTH = "EARTH"
    PAISA_CREDIT_INSTANT_LOAN = "PAISA_CREDIT_INSTANT_LOAN"
    ASSISTANT_GO_WEB = "ASSISTANT_GO_WEB"
    SHOWTIME_EVENTS = "SHOWTIME_EVENTS"
    KONARK = "KONARK"
    EXO_REFSERVER = "EXO_REFSERVER"
    MONITORING_PLATFORM = "MONITORING_PLATFORM"
    AUTOCAP = "AUTOCAP"
    PAYMENTS_ORCHESTRATION = "PAYMENTS_ORCHESTRATION"
    GMB_IOS = "GMB_IOS"
    ASSISTANT_KAIOS = "ASSISTANT_KAIOS"
    ADMOB_MOBILE = "ADMOB_MOBILE"
    SCREENERS = "SCREENERS"
    MILTON = "MILTON"
    GHIRE = "GHIRE"
    TRANSLATE_COMMUNITY_UI = "TRANSLATE_COMMUNITY_UI"
    ROAD_MAPPER = "ROAD_MAPPER"
    NEST = "NEST"
    ROLLOUTS_UI = "ROLLOUTS_UI"
    SHOPPING_PROPERTY = "SHOPPING_PROPERTY"
    SHOPPING_PROPERTY_NONPROD = "SHOPPING_PROPERTY_NONPROD"
    PAYMENTS_MERCHANT_VERTICALS_GAS = "PAYMENTS_MERCHANT_VERTICALS_GAS"
    PAISA_MOVIES = "PAISA_MOVIES"
    HUB_CALL = "HUB_CALL"
    WAYMO_SIMULATION_RESULTS = "WAYMO_SIMULATION_RESULTS"
    GSUITE_WORKFLOWS = "GSUITE_WORKFLOWS"
    FINANCE_WORKFLOWS = "FINANCE_WORKFLOWS"
    PAYMENTS_MERCHANT_VERTICALS_PARKING_UI = "PAYMENTS_MERCHANT_VERTICALS_PARKING_UI"
    TRAVEL = "TRAVEL"
    GABBLE = "GABBLE"
    APPS_EDU = "APPS_EDU"
    MYFI = "MYFI"
    CHOMCHOM = "CHOMCHOM"
    ASSISTANT_TOOLCHAIN = "ASSISTANT_TOOLCHAIN"
    YOUTUBE_ANSIBLE = "YOUTUBE_ANSIBLE"
    YOUTUBE_CI_KAPLA = "YOUTUBE_CI_KAPLA"
    GANTRY = "GANTRY"
    PAYMENTS_MERCHANT_CONSOLE = "PAYMENTS_MERCHANT_CONSOLE"
    SPLINTER = "SPLINTER"
    KINTARO = "KINTARO"
    MDM_ADMIN_CONSOLE = "MDM_ADMIN_CONSOLE"
    PAYMENTS_CONSUMER_CORE = "PAYMENTS_CONSUMER_CORE"
    INCIDENT_MANAGEMENT = "INCIDENT_MANAGEMENT"
    ONEGOOGLE_MOBILE = "ONEGOOGLE_MOBILE"
    ANURA = "ANURA"
    FINANCE_FGC = "FINANCE_FGC"
    PODCASTS_MANAGER = "PODCASTS_MANAGER"
    FILES = "FILES"
    YOUTUBE_POST_API = "YOUTUBE_POST_API"
    GSUITE_HUB = "GSUITE_HUB"
    TV_LAUNCHER = "TV_LAUNCHER"
    PAIDTASKS_FRONTEND = "PAIDTASKS_FRONTEND"
    ONE_REVIEWER_TOOL = "ONE_REVIEWER_TOOL"
    MEET_QUALITY_TOOL = "MEET_QUALITY_TOOL"
    TRAVEL_PLANNING = "TRAVEL_PLANNING"
    MEET = "MEET"
    PAISA_FOOD = "PAISA_FOOD"
    TINYTASK_TASKER = "TINYTASK_TASKER"
    FIELDOFFICER = "FIELDOFFICER"
    LENS_WEB = "LENS_WEB"
    HERALD = "HERALD"
    PAISA_MICROAPPS_WEB = "PAISA_MICROAPPS_WEB"
    BUG_OBSERVER = "BUG_OBSERVER"
    ATLAS = "ATLAS"
    DHARMA = "DHARMA"
    SNIPIT = "SNIPIT"
    PREMIUM_ASSISTANT = "PREMIUM_ASSISTANT"
    ONEREVIEWERTOOL = "ONEREVIEWERTOOL"
    CORONADO = "CORONADO"
    SYSTEM1 = "SYSTEM1"
    PUMICE = "PUMICE"
    BACKLIGHT = "BACKLIGHT"
    GLOSSARY_MANAGER = "GLOSSARY_MANAGER"
    UPGRADEPARTY = "UPGRADEPARTY"
    ONEDEV_WORKFLOW = "ONEDEV_WORKFLOW"
    AVALANCHE = "AVALANCHE"
    KORMO_SEEKER = "KORMO_SEEKER"
    ASSISTANT_PROFILE_YOURPEOPLE = "ASSISTANT_PROFILE_YOURPEOPLE"
    SMART_DISPLAY_WEB = "SMART_DISPLAY_WEB"
    DESKBOOKING = "DESKBOOKING"
    PAYMENTS_MERCHANT_VERTICALS_FOOD = "PAYMENTS_MERCHANT_VERTICALS_FOOD"
    VALUABLES_MERCHANT_CENTER = "VALUABLES_MERCHANT_CENTER"
    OFFSEC = "OFFSEC"
    SCHEDULE = "SCHEDULE"
    PAISA_SOCIAL_CAMPAIGNS = "PAISA_SOCIAL_CAMPAIGNS"
    WORDFLOW = "WORDFLOW"
    HEALTH_PLANFORCARE = "HEALTH_PLANFORCARE"
    DEEPMIND_ALPHASCHEDULE = "DEEPMIND_ALPHASCHEDULE"
    HOOLICHAT_UI = "HOOLICHAT_UI"
    YOUTUBE_CREATOR_STUDIO = "YOUTUBE_CREATOR_STUDIO"
    BRICKS = "BRICKS"
    PAYMENTS_MERCHANT_DATA_BUSINESS_INSIGHT = "PAYMENTS_MERCHANT_DATA_BUSINESS_INSIGHT"
    RECALL = "RECALL"
    NEST_GREENENERGY = "NEST_GREENENERGY"
    FRAP = "FRAP"
    PAYMENTS_MERCHANT_VERTICALS_GROCERY = "PAYMENTS_MERCHANT_VERTICALS_GROCERY"
    REVIEWS_WIDGET_API = "REVIEWS_WIDGET_API"
    INCIDENTFLOW = "INCIDENTFLOW"
    AREA120PROMODAY = "AREA120_PROMODAY"
    PINPOINT = "PINPOINT"
    TRANSCONSOLE = "TRANSCONSOLE"
    MARKETPLACE = "MARKETPLACE"
    SPORK = "SPORK"
    DASHER_SUSTAINABILITY = "DASHER_SUSTAINABILITY"

    def visit(
        self,
        unknown_application: typing.Callable[[], T_Result],
        gplus: typing.Callable[[], T_Result],
        gplus_web: typing.Callable[[], T_Result],
        gplus_ares_feature_provider: typing.Callable[[], T_Result],
        gplus_photos: typing.Callable[[], T_Result],
        gplus_hangout: typing.Callable[[], T_Result],
        gplus_events: typing.Callable[[], T_Result],
        gplus_squares: typing.Callable[[], T_Result],
        gplus_notifications: typing.Callable[[], T_Result],
        gplus_games: typing.Callable[[], T_Result],
        gplus_whats_hot: typing.Callable[[], T_Result],
        gplus_local: typing.Callable[[], T_Result],
        gplus_plus_pages: typing.Callable[[], T_Result],
        gplus_plus_pages_rss: typing.Callable[[], T_Result],
        gplus_profile: typing.Callable[[], T_Result],
        gplus_find_people: typing.Callable[[], T_Result],
        gplus_photo_editor: typing.Callable[[], T_Result],
        gplus_socialcast: typing.Callable[[], T_Result],
        gplus_interaction_events: typing.Callable[[], T_Result],
        gplus_entity_transfer: typing.Callable[[], T_Result],
        gplus_lis: typing.Callable[[], T_Result],
        gplus_drawbridge: typing.Callable[[], T_Result],
        gplus_dasher: typing.Callable[[], T_Result],
        gplus_dasher_takeout: typing.Callable[[], T_Result],
        paisa_merchant_console: typing.Callable[[], T_Result],
        geo_data_upload_staging: typing.Callable[[], T_Result],
        geo_data_upload: typing.Callable[[], T_Result],
        google_play_services: typing.Callable[[], T_Result],
        google_settings: typing.Callable[[], T_Result],
        third_party: typing.Callable[[], T_Result],
        picasa_photos: typing.Callable[[], T_Result],
        gmail_hangout: typing.Callable[[], T_Result],
        fountain: typing.Callable[[], T_Result],
        fountain_youtube: typing.Callable[[], T_Result],
        youtube_legacy_comment_migration: typing.Callable[[], T_Result],
        fountain_youtube_discuss: typing.Callable[[], T_Result],
        fountain_youtube_messages: typing.Callable[[], T_Result],
        youtube_autoshares: typing.Callable[[], T_Result],
        fountain_youtube_legacy_gdata: typing.Callable[[], T_Result],
        youtube_chown_pipeline: typing.Callable[[], T_Result],
        fountain_youtube_activity_log: typing.Callable[[], T_Result],
        fountain_youtube_admin: typing.Callable[[], T_Result],
        youtube_held_comment_expiry: typing.Callable[[], T_Result],
        onemarket_calendar: typing.Callable[[], T_Result],
        focus_frontend: typing.Callable[[], T_Result],
        url_sharebox: typing.Callable[[], T_Result],
        reader: typing.Callable[[], T_Result],
        google_mail: typing.Callable[[], T_Result],
        plus_share: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        checkin: typing.Callable[[], T_Result],
        frames: typing.Callable[[], T_Result],
        photos_chromeapp: typing.Callable[[], T_Result],
        mobile_basic: typing.Callable[[], T_Result],
        glassware: typing.Callable[[], T_Result],
        games: typing.Callable[[], T_Result],
        third_party_stream_everywhere_single_post_widget: typing.Callable[[], T_Result],
        play_store: typing.Callable[[], T_Result],
        gmail_inbox_posts: typing.Callable[[], T_Result],
        gmail_recent_posts: typing.Callable[[], T_Result],
        sidecar: typing.Callable[[], T_Result],
        google_quick_search_box: typing.Callable[[], T_Result],
        wallet: typing.Callable[[], T_Result],
        frameless_sharebox: typing.Callable[[], T_Result],
        youtube_capture: typing.Callable[[], T_Result],
        youtube_watch_page_share: typing.Callable[[], T_Result],
        youtube_reactr: typing.Callable[[], T_Result],
        youtube_mango: typing.Callable[[], T_Result],
        youtube_reactr_takeout: typing.Callable[[], T_Result],
        youtube_comments_notification: typing.Callable[[], T_Result],
        youtube_comments_timed: typing.Callable[[], T_Result],
        youtube_comments_engagement_p13n: typing.Callable[[], T_Result],
        youtube_comments_legal_takeout: typing.Callable[[], T_Result],
        youtube_comments_indexing: typing.Callable[[], T_Result],
        youtube_comments_newest_first: typing.Callable[[], T_Result],
        youtube_comments_backend: typing.Callable[[], T_Result],
        youtube_subscriptions_feeds: typing.Callable[[], T_Result],
        youtube_comment_api: typing.Callable[[], T_Result],
        ghub_comments: typing.Callable[[], T_Result],
        google_keep: typing.Callable[[], T_Result],
        vega: typing.Callable[[], T_Result],
        social_reviews: typing.Callable[[], T_Result],
        play_movies: typing.Callable[[], T_Result],
        gmail: typing.Callable[[], T_Result],
        gmail_go: typing.Callable[[], T_Result],
        helpouts: typing.Callable[[], T_Result],
        maps: typing.Callable[[], T_Result],
        maps_engine_mobile: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        play_newsstand: typing.Callable[[], T_Result],
        fitness: typing.Callable[[], T_Result],
        wear_health: typing.Callable[[], T_Result],
        wear_health_provisioning: typing.Callable[[], T_Result],
        play_books: typing.Callable[[], T_Result],
        instore: typing.Callable[[], T_Result],
        play_music: typing.Callable[[], T_Result],
        google_chrome: typing.Callable[[], T_Result],
        location_flare: typing.Callable[[], T_Result],
        news_weather: typing.Callable[[], T_Result],
        promoted_posts: typing.Callable[[], T_Result],
        cloud_print: typing.Callable[[], T_Result],
        cloud_devices: typing.Callable[[], T_Result],
        cpanel: typing.Callable[[], T_Result],
        drive: typing.Callable[[], T_Result],
        classroom: typing.Callable[[], T_Result],
        stories: typing.Callable[[], T_Result],
        google_analytics: typing.Callable[[], T_Result],
        location_sample: typing.Callable[[], T_Result],
        bigtop: typing.Callable[[], T_Result],
        google_cast: typing.Callable[[], T_Result],
        authzen: typing.Callable[[], T_Result],
        parents: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        docs: typing.Callable[[], T_Result],
        photos: typing.Callable[[], T_Result],
        photos_takeout: typing.Callable[[], T_Result],
        photos_abuse: typing.Callable[[], T_Result],
        simba_mobile: typing.Callable[[], T_Result],
        google_jobs: typing.Callable[[], T_Result],
        cloud_platform: typing.Callable[[], T_Result],
        cloud_platform_web: typing.Callable[[], T_Result],
        firefox_browser: typing.Callable[[], T_Result],
        moviemaker: typing.Callable[[], T_Result],
        moviemaker_photos: typing.Callable[[], T_Result],
        google_stars: typing.Callable[[], T_Result],
        snapseed: typing.Callable[[], T_Result],
        blogger: typing.Callable[[], T_Result],
        device_policy: typing.Callable[[], T_Result],
        doubleclick_creative_preview: typing.Callable[[], T_Result],
        unicorn: typing.Callable[[], T_Result],
        adwords_mobile: typing.Callable[[], T_Result],
        family_compass: typing.Callable[[], T_Result],
        auth_grant_credential: typing.Callable[[], T_Result],
        hallway: typing.Callable[[], T_Result],
        family_camera: typing.Callable[[], T_Result],
        ender: typing.Callable[[], T_Result],
        maps_views: typing.Callable[[], T_Result],
        tablescape: typing.Callable[[], T_Result],
        topaz: typing.Callable[[], T_Result],
        fiber: typing.Callable[[], T_Result],
        atari: typing.Callable[[], T_Result],
        ridematch: typing.Callable[[], T_Result],
        gmoney: typing.Callable[[], T_Result],
        google_express: typing.Callable[[], T_Result],
        consumer_photo_editor: typing.Callable[[], T_Result],
        jetstream: typing.Callable[[], T_Result],
        social_serendipity: typing.Callable[[], T_Result],
        one_today: typing.Callable[[], T_Result],
        profiles: typing.Callable[[], T_Result],
        social_polls: typing.Callable[[], T_Result],
        spaces: typing.Callable[[], T_Result],
        adwords_express: typing.Callable[[], T_Result],
        identity: typing.Callable[[], T_Result],
        identity_frontend_visual_elements: typing.Callable[[], T_Result],
        youtube_backstage: typing.Callable[[], T_Result],
        youtube_backstage_admin: typing.Callable[[], T_Result],
        youtube_unplugged: typing.Callable[[], T_Result],
        youtube_music: typing.Callable[[], T_Result],
        hub: typing.Callable[[], T_Result],
        android_edu_provisioning: typing.Callable[[], T_Result],
        android_wear: typing.Callable[[], T_Result],
        chromecast: typing.Callable[[], T_Result],
        onthego: typing.Callable[[], T_Result],
        adsense: typing.Callable[[], T_Result],
        project_fi: typing.Callable[[], T_Result],
        jam: typing.Callable[[], T_Result],
        huddle: typing.Callable[[], T_Result],
        car_app: typing.Callable[[], T_Result],
        tailormade: typing.Callable[[], T_Result],
        activity_log: typing.Callable[[], T_Result],
        spaces_activity_log: typing.Callable[[], T_Result],
        photos_activity_log: typing.Callable[[], T_Result],
        memegen: typing.Callable[[], T_Result],
        society: typing.Callable[[], T_Result],
        society_chat: typing.Callable[[], T_Result],
        highlight: typing.Callable[[], T_Result],
        youtube_live: typing.Callable[[], T_Result],
        youtube_live_activity_log: typing.Callable[[], T_Result],
        youtube_live_takeout: typing.Callable[[], T_Result],
        cardboard_camera: typing.Callable[[], T_Result],
        play_developer_console: typing.Callable[[], T_Result],
        mixx: typing.Callable[[], T_Result],
        chrome_remote_desktop: typing.Callable[[], T_Result],
        hot_lane: typing.Callable[[], T_Result],
        contacts: typing.Callable[[], T_Result],
        contactsheet: typing.Callable[[], T_Result],
        hovercard: typing.Callable[[], T_Result],
        dory: typing.Callable[[], T_Result],
        spectrum: typing.Callable[[], T_Result],
        dynamite: typing.Callable[[], T_Result],
        dasher_user_hub: typing.Callable[[], T_Result],
        cultural: typing.Callable[[], T_Result],
        boond: typing.Callable[[], T_Result],
        expeditions: typing.Callable[[], T_Result],
        photo_album_archive: typing.Callable[[], T_Result],
        gammago: typing.Callable[[], T_Result],
        fireball: typing.Callable[[], T_Result],
        supply_chain_central: typing.Callable[[], T_Result],
        paisa: typing.Callable[[], T_Result],
        sandclock: typing.Callable[[], T_Result],
        account_settings_mobile: typing.Callable[[], T_Result],
        google_voice: typing.Callable[[], T_Result],
        wing_marketplace: typing.Callable[[], T_Result],
        chime: typing.Callable[[], T_Result],
        lifescience_frontends: typing.Callable[[], T_Result],
        wylo_today: typing.Callable[[], T_Result],
        naksha_consumer: typing.Callable[[], T_Result],
        enterprise_enrollment: typing.Callable[[], T_Result],
        improv: typing.Callable[[], T_Result],
        translate: typing.Callable[[], T_Result],
        social_engage: typing.Callable[[], T_Result],
        corpcam: typing.Callable[[], T_Result],
        android_contacts: typing.Callable[[], T_Result],
        curator: typing.Callable[[], T_Result],
        travel_booking: typing.Callable[[], T_Result],
        social_discovery: typing.Callable[[], T_Result],
        gpost: typing.Callable[[], T_Result],
        paidtasks: typing.Callable[[], T_Result],
        primer: typing.Callable[[], T_Result],
        local_discovery: typing.Callable[[], T_Result],
        baseline: typing.Callable[[], T_Result],
        quartz: typing.Callable[[], T_Result],
        dpanel: typing.Callable[[], T_Result],
        trips: typing.Callable[[], T_Result],
        home_services: typing.Callable[[], T_Result],
        socialgood: typing.Callable[[], T_Result],
        loupe: typing.Callable[[], T_Result],
        ugc_live_comments: typing.Callable[[], T_Result],
        family_link: typing.Callable[[], T_Result],
        g3doc: typing.Callable[[], T_Result],
        moma: typing.Callable[[], T_Result],
        dasher_admin_console: typing.Callable[[], T_Result],
        dasher_commerce_console: typing.Callable[[], T_Result],
        travel_vacations: typing.Callable[[], T_Result],
        trends: typing.Callable[[], T_Result],
        tasks: typing.Callable[[], T_Result],
        vimes: typing.Callable[[], T_Result],
        security_event_manager: typing.Callable[[], T_Result],
        vr_eva: typing.Callable[[], T_Result],
        mindsearch: typing.Callable[[], T_Result],
        mindsearch_admin: typing.Callable[[], T_Result],
        android_auto: typing.Callable[[], T_Result],
        cloudcast_textchat: typing.Callable[[], T_Result],
        apps_assistant_overlay: typing.Callable[[], T_Result],
        search_console: typing.Callable[[], T_Result],
        chrome_web_store: typing.Callable[[], T_Result],
        save: typing.Callable[[], T_Result],
        food_ordering: typing.Callable[[], T_Result],
        social_recovery: typing.Callable[[], T_Result],
        android_onboard_web: typing.Callable[[], T_Result],
        wear_home: typing.Callable[[], T_Result],
        fact_check_explorer: typing.Callable[[], T_Result],
        allo: typing.Callable[[], T_Result],
        family_link_helper: typing.Callable[[], T_Result],
        proxy_gal_provider: typing.Callable[[], T_Result],
        onegoogle: typing.Callable[[], T_Result],
        onegoogle_async: typing.Callable[[], T_Result],
        wicked: typing.Callable[[], T_Result],
        sheets: typing.Callable[[], T_Result],
        slides: typing.Callable[[], T_Result],
        assistant_explore_web: typing.Callable[[], T_Result],
        assistant_settings_web_ui: typing.Callable[[], T_Result],
        android_dialer: typing.Callable[[], T_Result],
        klopfklopf: typing.Callable[[], T_Result],
        lageplan: typing.Callable[[], T_Result],
        science_journal: typing.Callable[[], T_Result],
        hire: typing.Callable[[], T_Result],
        zandria: typing.Callable[[], T_Result],
        dasher_reseller_frontend: typing.Callable[[], T_Result],
        zoomsights: typing.Callable[[], T_Result],
        ugc_live_comments_takeout: typing.Callable[[], T_Result],
        guardian: typing.Callable[[], T_Result],
        guardian_corp: typing.Callable[[], T_Result],
        google_my_business: typing.Callable[[], T_Result],
        presto_alp: typing.Callable[[], T_Result],
        presto_fe: typing.Callable[[], T_Result],
        kids_home: typing.Callable[[], T_Result],
        opa: typing.Callable[[], T_Result],
        subscribewithgoogle_client: typing.Callable[[], T_Result],
        reveal: typing.Callable[[], T_Result],
        android_native_onboarding: typing.Callable[[], T_Result],
        amp_actions: typing.Callable[[], T_Result],
        spot: typing.Callable[[], T_Result],
        medical_scribe: typing.Callable[[], T_Result],
        medical_scribe_tasking: typing.Callable[[], T_Result],
        dasher_rules_frontend: typing.Callable[[], T_Result],
        android_tv_launcherx: typing.Callable[[], T_Result],
        android_tv_setup_wizard: typing.Callable[[], T_Result],
        sos_live_comments: typing.Callable[[], T_Result],
        gmail_locker_ui: typing.Callable[[], T_Result],
        polyglot: typing.Callable[[], T_Result],
        plx: typing.Callable[[], T_Result],
        groups_ui: typing.Callable[[], T_Result],
        msv: typing.Callable[[], T_Result],
        wolverine: typing.Callable[[], T_Result],
        mic: typing.Callable[[], T_Result],
        forms: typing.Callable[[], T_Result],
        arcore: typing.Callable[[], T_Result],
        android_emergency: typing.Callable[[], T_Result],
        lenslet: typing.Callable[[], T_Result],
        medical_labeling: typing.Callable[[], T_Result],
        g_suite_add_ons: typing.Callable[[], T_Result],
        location_history_consent_android_library: typing.Callable[[], T_Result],
        payments_web5: typing.Callable[[], T_Result],
        apps_platform_console: typing.Callable[[], T_Result],
        introspect: typing.Callable[[], T_Result],
        nga: typing.Callable[[], T_Result],
        supply_chain_hw_chp2: typing.Callable[[], T_Result],
        duc_companion: typing.Callable[[], T_Result],
        automon: typing.Callable[[], T_Result],
        tv_live_comments: typing.Callable[[], T_Result],
        gup_peeps: typing.Callable[[], T_Result],
        focus_sync_adapter_v1: typing.Callable[[], T_Result],
        nova: typing.Callable[[], T_Result],
        nova_staging: typing.Callable[[], T_Result],
        dasher_data_classification_frontend: typing.Callable[[], T_Result],
        google_admin: typing.Callable[[], T_Result],
        message_processor: typing.Callable[[], T_Result],
        email_processor: typing.Callable[[], T_Result],
        engage_pipeline: typing.Callable[[], T_Result],
        auto_doc_prober: typing.Callable[[], T_Result],
        doc_prober: typing.Callable[[], T_Result],
        frames_delete_sync: typing.Callable[[], T_Result],
        embeds_migration: typing.Callable[[], T_Result],
        social_reviews_sync: typing.Callable[[], T_Result],
        guns: typing.Callable[[], T_Result],
        postbox_oneoff: typing.Callable[[], T_Result],
        plus_api_oneoff: typing.Callable[[], T_Result],
        stanza_activity_post_delete_sync: typing.Callable[[], T_Result],
        graph_prober: typing.Callable[[], T_Result],
        stanza_periodic: typing.Callable[[], T_Result],
        madison_periodic: typing.Callable[[], T_Result],
        papyrus_periodic: typing.Callable[[], T_Result],
        photos_backend: typing.Callable[[], T_Result],
        redbox_backend: typing.Callable[[], T_Result],
        photos_fife: typing.Callable[[], T_Result],
        abuseiam: typing.Callable[[], T_Result],
        ares: typing.Callable[[], T_Result],
        stream_indexing: typing.Callable[[], T_Result],
        stanza_indexing: typing.Callable[[], T_Result],
        stanza: typing.Callable[[], T_Result],
        stanza_moonshine_indexing: typing.Callable[[], T_Result],
        stream_actions: typing.Callable[[], T_Result],
        stream_config: typing.Callable[[], T_Result],
        stream_service: typing.Callable[[], T_Result],
        stream_delete: typing.Callable[[], T_Result],
        kwyjibo: typing.Callable[[], T_Result],
        stanza_test: typing.Callable[[], T_Result],
        test_application: typing.Callable[[], T_Result],
        social_annotation_service: typing.Callable[[], T_Result],
        annotation_service_stanza_listener: typing.Callable[[], T_Result],
        sbe_playground: typing.Callable[[], T_Result],
        expo: typing.Callable[[], T_Result],
        android_vr_home: typing.Callable[[], T_Result],
        youtube_blarney_stone: typing.Callable[[], T_Result],
        social_events: typing.Callable[[], T_Result],
        emergency_assist: typing.Callable[[], T_Result],
        ads_integrity_enforcer: typing.Callable[[], T_Result],
        ads_integrity_enforcement_manager: typing.Callable[[], T_Result],
        ads_integrity_explorer: typing.Callable[[], T_Result],
        ads_integrity_reviewer: typing.Callable[[], T_Result],
        gplus_collexion_pipeline: typing.Callable[[], T_Result],
        gplus_offline: typing.Callable[[], T_Result],
        papyrus: typing.Callable[[], T_Result],
        youtube_admin: typing.Callable[[], T_Result],
        youtube_admin_review_queue_pacing: typing.Callable[[], T_Result],
        youtube_tns_vertical_manager: typing.Callable[[], T_Result],
        youtube_decider: typing.Callable[[], T_Result],
        youtube_tns_action: typing.Callable[[], T_Result],
        youtube_external_links: typing.Callable[[], T_Result],
        focus_backend_batch: typing.Callable[[], T_Result],
        teamspaces: typing.Callable[[], T_Result],
        assistant_opa: typing.Callable[[], T_Result],
        trasnlation_memory_manager: typing.Callable[[], T_Result],
        threadit: typing.Callable[[], T_Result],
        resource_symphony: typing.Callable[[], T_Result],
        l10n_infra_shared: typing.Callable[[], T_Result],
        work_tracker: typing.Callable[[], T_Result],
        ariane: typing.Callable[[], T_Result],
        colab_internal: typing.Callable[[], T_Result],
        colab_external: typing.Callable[[], T_Result],
        talent_grow: typing.Callable[[], T_Result],
        rocket_labs: typing.Callable[[], T_Result],
        my_google_families: typing.Callable[[], T_Result],
        data_studio: typing.Callable[[], T_Result],
        legal_contracts: typing.Callable[[], T_Result],
        brief: typing.Callable[[], T_Result],
        hardware_mfg_data_venus: typing.Callable[[], T_Result],
        betterbug: typing.Callable[[], T_Result],
        dcms: typing.Callable[[], T_Result],
        play_books_pubeng: typing.Callable[[], T_Result],
        yaqs: typing.Callable[[], T_Result],
        prosper: typing.Callable[[], T_Result],
        campaign_automation_tool: typing.Callable[[], T_Result],
        hiring: typing.Callable[[], T_Result],
        datacenter_software: typing.Callable[[], T_Result],
        marketing_workflows: typing.Callable[[], T_Result],
        youtube_parent_tools: typing.Callable[[], T_Result],
        reliability_insights_pst: typing.Callable[[], T_Result],
        customer_care_portal: typing.Callable[[], T_Result],
        fusion: typing.Callable[[], T_Result],
        production2020uie: typing.Callable[[], T_Result],
        speakeasy: typing.Callable[[], T_Result],
        gpay_release_ops: typing.Callable[[], T_Result],
        skillsstack: typing.Callable[[], T_Result],
        whostory: typing.Callable[[], T_Result],
        bettany: typing.Callable[[], T_Result],
        basecamp: typing.Callable[[], T_Result],
        culture_events_calendar: typing.Callable[[], T_Result],
        databridge_console: typing.Callable[[], T_Result],
        commstar: typing.Callable[[], T_Result],
        cddb: typing.Callable[[], T_Result],
        monospace: typing.Callable[[], T_Result],
        my_account: typing.Callable[[], T_Result],
        nudgeit_campaign_manager: typing.Callable[[], T_Result],
        decs: typing.Callable[[], T_Result],
        gsox_mochi: typing.Callable[[], T_Result],
        pmw_ti: typing.Callable[[], T_Result],
        accessibility_tracker: typing.Callable[[], T_Result],
        duckieweb: typing.Callable[[], T_Result],
        matterspace: typing.Callable[[], T_Result],
        waymo_triage_tooling: typing.Callable[[], T_Result],
        twentypercent_jobpostings: typing.Callable[[], T_Result],
        engagements: typing.Callable[[], T_Result],
        cloudconnect: typing.Callable[[], T_Result],
        personal_agent: typing.Callable[[], T_Result],
        mobile_harness: typing.Callable[[], T_Result],
        looker_studio_pro: typing.Callable[[], T_Result],
        support_classification_ui: typing.Callable[[], T_Result],
        notebooklm: typing.Callable[[], T_Result],
        zombie_cloud: typing.Callable[[], T_Result],
        relationships: typing.Callable[[], T_Result],
        apps_workflow: typing.Callable[[], T_Result],
        deprecated_quickstart_flume: typing.Callable[[], T_Result],
        duo_client: typing.Callable[[], T_Result],
        albert: typing.Callable[[], T_Result],
        people_playground: typing.Callable[[], T_Result],
        gplus_post_recommender: typing.Callable[[], T_Result],
        images: typing.Callable[[], T_Result],
        google_store: typing.Callable[[], T_Result],
        gconnect_mustard: typing.Callable[[], T_Result],
        madden: typing.Callable[[], T_Result],
        mobdog: typing.Callable[[], T_Result],
        gboard: typing.Callable[[], T_Result],
        recorder: typing.Callable[[], T_Result],
        unmapped_legacy_gplus_source: typing.Callable[[], T_Result],
        podium: typing.Callable[[], T_Result],
        gsa_fuse: typing.Callable[[], T_Result],
        honeyphish: typing.Callable[[], T_Result],
        social_annotation_service_backfill: typing.Callable[[], T_Result],
        contact_hr: typing.Callable[[], T_Result],
        paisa_wander: typing.Callable[[], T_Result],
        nextgenretail_self_order: typing.Callable[[], T_Result],
        unset_application: typing.Callable[[], T_Result],
        unknown_first_party_application: typing.Callable[[], T_Result],
        wabel: typing.Callable[[], T_Result],
        video_hangout: typing.Callable[[], T_Result],
        video_hangout_lite: typing.Callable[[], T_Result],
        video_hangout_gvc: typing.Callable[[], T_Result],
        video_hangout_present: typing.Callable[[], T_Result],
        video_hangout_hoa: typing.Callable[[], T_Result],
        video_hangout_tee: typing.Callable[[], T_Result],
        video_hangout_sdk: typing.Callable[[], T_Result],
        video_hangout_envoy: typing.Callable[[], T_Result],
        babel: typing.Callable[[], T_Result],
        babel_nova: typing.Callable[[], T_Result],
        wabel_mediacall: typing.Callable[[], T_Result],
        hangout_start_page: typing.Callable[[], T_Result],
        express_lane: typing.Callable[[], T_Result],
        meetings_android: typing.Callable[[], T_Result],
        express_lane_boq: typing.Callable[[], T_Result],
        rtc_fleet_mgmt: typing.Callable[[], T_Result],
        stax: typing.Callable[[], T_Result],
        rigel: typing.Callable[[], T_Result],
        photos_scanner: typing.Callable[[], T_Result],
        photos_library_api: typing.Callable[[], T_Result],
        photos_partner_api: typing.Callable[[], T_Result],
        vault: typing.Callable[[], T_Result],
        prof: typing.Callable[[], T_Result],
        total: typing.Callable[[], T_Result],
        total_zero_party: typing.Callable[[], T_Result],
        total_first_party: typing.Callable[[], T_Result],
        total_third_party: typing.Callable[[], T_Result],
        total_internal: typing.Callable[[], T_Result],
        total_unknown: typing.Callable[[], T_Result],
        total_minus_youtube: typing.Callable[[], T_Result],
        total_first_party_with_primary_intent_to_share_to_gplus: typing.Callable[[], T_Result],
        total_first_party_with_secondary_intent_to_share_to_gplus: typing.Callable[[], T_Result],
        total_gplus: typing.Callable[[], T_Result],
        total_social_apps: typing.Callable[[], T_Result],
        crowd_compute: typing.Callable[[], T_Result],
        khazana: typing.Callable[[], T_Result],
        lighter_gmm: typing.Callable[[], T_Result],
        lighter_gmb: typing.Callable[[], T_Result],
        myactivity: typing.Callable[[], T_Result],
        blog_compass: typing.Callable[[], T_Result],
        concord: typing.Callable[[], T_Result],
        navstar: typing.Callable[[], T_Result],
        settings_intelligence: typing.Callable[[], T_Result],
        topaz_teams: typing.Callable[[], T_Result],
        gemagent: typing.Callable[[], T_Result],
        dumbledore: typing.Callable[[], T_Result],
        google_one: typing.Callable[[], T_Result],
        nbu_gconnect_kimchi: typing.Callable[[], T_Result],
        fastdash: typing.Callable[[], T_Result],
        aquarius_lapis: typing.Callable[[], T_Result],
        dasher_reporting: typing.Callable[[], T_Result],
        gconnect_picard: typing.Callable[[], T_Result],
        google_jacquard: typing.Callable[[], T_Result],
        google_go: typing.Callable[[], T_Result],
        buganizer: typing.Callable[[], T_Result],
        docos_mentions: typing.Callable[[], T_Result],
        trix_waffle: typing.Callable[[], T_Result],
        share_service: typing.Callable[[], T_Result],
        android_safety: typing.Callable[[], T_Result],
        cloudcast_textchat_takeout: typing.Callable[[], T_Result],
        assistant_go: typing.Callable[[], T_Result],
        flourish: typing.Callable[[], T_Result],
        alecs: typing.Callable[[], T_Result],
        nandhi: typing.Callable[[], T_Result],
        google_recorder: typing.Callable[[], T_Result],
        contact_store: typing.Callable[[], T_Result],
        profile_card: typing.Callable[[], T_Result],
        espresso: typing.Callable[[], T_Result],
        people_companion: typing.Callable[[], T_Result],
        photos_go: typing.Callable[[], T_Result],
        yeti: typing.Callable[[], T_Result],
        bloom: typing.Callable[[], T_Result],
        field_officer: typing.Callable[[], T_Result],
        urban_mobility: typing.Callable[[], T_Result],
        familycare: typing.Callable[[], T_Result],
        intuitive_platform: typing.Callable[[], T_Result],
        nbu_cricket_world_cup: typing.Callable[[], T_Result],
        integration_platform: typing.Callable[[], T_Result],
        cros_scaling_staging: typing.Callable[[], T_Result],
        cros_scaling_prod: typing.Callable[[], T_Result],
        assistant_proactive_suggestions: typing.Callable[[], T_Result],
        privacy_one: typing.Callable[[], T_Result],
        paisa_merchant: typing.Callable[[], T_Result],
        assistjs: typing.Callable[[], T_Result],
        travel_hotelier: typing.Callable[[], T_Result],
        photos_kindygram: typing.Callable[[], T_Result],
        android_messages: typing.Callable[[], T_Result],
        travel_hotel_editor: typing.Callable[[], T_Result],
        vistaar: typing.Callable[[], T_Result],
        vistaar_dev: typing.Callable[[], T_Result],
        gsuite_growth: typing.Callable[[], T_Result],
        eldar: typing.Callable[[], T_Result],
        gmb_android: typing.Callable[[], T_Result],
        shopping_list: typing.Callable[[], T_Result],
        earth: typing.Callable[[], T_Result],
        paisa_credit_instant_loan: typing.Callable[[], T_Result],
        assistant_go_web: typing.Callable[[], T_Result],
        showtime_events: typing.Callable[[], T_Result],
        konark: typing.Callable[[], T_Result],
        exo_refserver: typing.Callable[[], T_Result],
        monitoring_platform: typing.Callable[[], T_Result],
        autocap: typing.Callable[[], T_Result],
        payments_orchestration: typing.Callable[[], T_Result],
        gmb_ios: typing.Callable[[], T_Result],
        assistant_kaios: typing.Callable[[], T_Result],
        admob_mobile: typing.Callable[[], T_Result],
        screeners: typing.Callable[[], T_Result],
        milton: typing.Callable[[], T_Result],
        ghire: typing.Callable[[], T_Result],
        translate_community_ui: typing.Callable[[], T_Result],
        road_mapper: typing.Callable[[], T_Result],
        nest: typing.Callable[[], T_Result],
        rollouts_ui: typing.Callable[[], T_Result],
        shopping_property: typing.Callable[[], T_Result],
        shopping_property_nonprod: typing.Callable[[], T_Result],
        payments_merchant_verticals_gas: typing.Callable[[], T_Result],
        paisa_movies: typing.Callable[[], T_Result],
        hub_call: typing.Callable[[], T_Result],
        waymo_simulation_results: typing.Callable[[], T_Result],
        gsuite_workflows: typing.Callable[[], T_Result],
        finance_workflows: typing.Callable[[], T_Result],
        payments_merchant_verticals_parking_ui: typing.Callable[[], T_Result],
        travel: typing.Callable[[], T_Result],
        gabble: typing.Callable[[], T_Result],
        apps_edu: typing.Callable[[], T_Result],
        myfi: typing.Callable[[], T_Result],
        chomchom: typing.Callable[[], T_Result],
        assistant_toolchain: typing.Callable[[], T_Result],
        youtube_ansible: typing.Callable[[], T_Result],
        youtube_ci_kapla: typing.Callable[[], T_Result],
        gantry: typing.Callable[[], T_Result],
        payments_merchant_console: typing.Callable[[], T_Result],
        splinter: typing.Callable[[], T_Result],
        kintaro: typing.Callable[[], T_Result],
        mdm_admin_console: typing.Callable[[], T_Result],
        payments_consumer_core: typing.Callable[[], T_Result],
        incident_management: typing.Callable[[], T_Result],
        onegoogle_mobile: typing.Callable[[], T_Result],
        anura: typing.Callable[[], T_Result],
        finance_fgc: typing.Callable[[], T_Result],
        podcasts_manager: typing.Callable[[], T_Result],
        files: typing.Callable[[], T_Result],
        youtube_post_api: typing.Callable[[], T_Result],
        gsuite_hub: typing.Callable[[], T_Result],
        tv_launcher: typing.Callable[[], T_Result],
        paidtasks_frontend: typing.Callable[[], T_Result],
        one_reviewer_tool: typing.Callable[[], T_Result],
        meet_quality_tool: typing.Callable[[], T_Result],
        travel_planning: typing.Callable[[], T_Result],
        meet: typing.Callable[[], T_Result],
        paisa_food: typing.Callable[[], T_Result],
        tinytask_tasker: typing.Callable[[], T_Result],
        fieldofficer: typing.Callable[[], T_Result],
        lens_web: typing.Callable[[], T_Result],
        herald: typing.Callable[[], T_Result],
        paisa_microapps_web: typing.Callable[[], T_Result],
        bug_observer: typing.Callable[[], T_Result],
        atlas: typing.Callable[[], T_Result],
        dharma: typing.Callable[[], T_Result],
        snipit: typing.Callable[[], T_Result],
        premium_assistant: typing.Callable[[], T_Result],
        onereviewertool: typing.Callable[[], T_Result],
        coronado: typing.Callable[[], T_Result],
        system1: typing.Callable[[], T_Result],
        pumice: typing.Callable[[], T_Result],
        backlight: typing.Callable[[], T_Result],
        glossary_manager: typing.Callable[[], T_Result],
        upgradeparty: typing.Callable[[], T_Result],
        onedev_workflow: typing.Callable[[], T_Result],
        avalanche: typing.Callable[[], T_Result],
        kormo_seeker: typing.Callable[[], T_Result],
        assistant_profile_yourpeople: typing.Callable[[], T_Result],
        smart_display_web: typing.Callable[[], T_Result],
        deskbooking: typing.Callable[[], T_Result],
        payments_merchant_verticals_food: typing.Callable[[], T_Result],
        valuables_merchant_center: typing.Callable[[], T_Result],
        offsec: typing.Callable[[], T_Result],
        schedule: typing.Callable[[], T_Result],
        paisa_social_campaigns: typing.Callable[[], T_Result],
        wordflow: typing.Callable[[], T_Result],
        health_planforcare: typing.Callable[[], T_Result],
        deepmind_alphaschedule: typing.Callable[[], T_Result],
        hoolichat_ui: typing.Callable[[], T_Result],
        youtube_creator_studio: typing.Callable[[], T_Result],
        bricks: typing.Callable[[], T_Result],
        payments_merchant_data_business_insight: typing.Callable[[], T_Result],
        recall: typing.Callable[[], T_Result],
        nest_greenenergy: typing.Callable[[], T_Result],
        frap: typing.Callable[[], T_Result],
        payments_merchant_verticals_grocery: typing.Callable[[], T_Result],
        reviews_widget_api: typing.Callable[[], T_Result],
        incidentflow: typing.Callable[[], T_Result],
        area120promoday: typing.Callable[[], T_Result],
        pinpoint: typing.Callable[[], T_Result],
        transconsole: typing.Callable[[], T_Result],
        marketplace: typing.Callable[[], T_Result],
        spork: typing.Callable[[], T_Result],
        dasher_sustainability: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UNKNOWN_APPLICATION:
            return unknown_application()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS:
            return gplus()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_WEB:
            return gplus_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_ARES_FEATURE_PROVIDER:
            return gplus_ares_feature_provider()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_PHOTOS:
            return gplus_photos()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_HANGOUT:
            return gplus_hangout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_EVENTS:
            return gplus_events()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_SQUARES:
            return gplus_squares()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_NOTIFICATIONS:
            return gplus_notifications()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_GAMES:
            return gplus_games()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_WHATS_HOT:
            return gplus_whats_hot()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_LOCAL:
            return gplus_local()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_PLUS_PAGES:
            return gplus_plus_pages()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_PLUS_PAGES_RSS:
            return gplus_plus_pages_rss()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_PROFILE:
            return gplus_profile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_FIND_PEOPLE:
            return gplus_find_people()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_PHOTO_EDITOR:
            return gplus_photo_editor()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_SOCIALCAST:
            return gplus_socialcast()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_INTERACTION_EVENTS:
            return gplus_interaction_events()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_ENTITY_TRANSFER:
            return gplus_entity_transfer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_LIS:
            return gplus_lis()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_DRAWBRIDGE:
            return gplus_drawbridge()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_DASHER:
            return gplus_dasher()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_DASHER_TAKEOUT:
            return gplus_dasher_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_MERCHANT_CONSOLE:
            return paisa_merchant_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GEO_DATA_UPLOAD_STAGING:
            return geo_data_upload_staging()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GEO_DATA_UPLOAD:
            return geo_data_upload()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_PLAY_SERVICES:
            return google_play_services()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_SETTINGS:
            return google_settings()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.THIRD_PARTY:
            return third_party()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PICASA_PHOTOS:
            return picasa_photos()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL_HANGOUT:
            return gmail_hangout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN:
            return fountain()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE:
            return fountain_youtube()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_LEGACY_COMMENT_MIGRATION:
            return youtube_legacy_comment_migration()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE_DISCUSS:
            return fountain_youtube_discuss()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE_MESSAGES:
            return fountain_youtube_messages()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_AUTOSHARES:
            return youtube_autoshares()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE_LEGACY_GDATA:
            return fountain_youtube_legacy_gdata()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_CHOWN_PIPELINE:
            return youtube_chown_pipeline()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE_ACTIVITY_LOG:
            return fountain_youtube_activity_log()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOUNTAIN_YOUTUBE_ADMIN:
            return fountain_youtube_admin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_HELD_COMMENT_EXPIRY:
            return youtube_held_comment_expiry()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEMARKET_CALENDAR:
            return onemarket_calendar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOCUS_FRONTEND:
            return focus_frontend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.URL_SHAREBOX:
            return url_sharebox()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.READER:
            return reader()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_MAIL:
            return google_mail()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLUS_SHARE:
            return plus_share()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE:
            return youtube()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHECKIN:
            return checkin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FRAMES:
            return frames()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_CHROMEAPP:
            return photos_chromeapp()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOBILE_BASIC:
            return mobile_basic()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GLASSWARE:
            return glassware()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GAMES:
            return games()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.THIRD_PARTY_STREAM_EVERYWHERE_SINGLE_POST_WIDGET:
            return third_party_stream_everywhere_single_post_widget()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_STORE:
            return play_store()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL_INBOX_POSTS:
            return gmail_inbox_posts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL_RECENT_POSTS:
            return gmail_recent_posts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SIDECAR:
            return sidecar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_QUICK_SEARCH_BOX:
            return google_quick_search_box()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WALLET:
            return wallet()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FRAMELESS_SHAREBOX:
            return frameless_sharebox()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_CAPTURE:
            return youtube_capture()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_WATCH_PAGE_SHARE:
            return youtube_watch_page_share()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_REACTR:
            return youtube_reactr()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_MANGO:
            return youtube_mango()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_REACTR_TAKEOUT:
            return youtube_reactr_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_NOTIFICATION:
            return youtube_comments_notification()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_TIMED:
            return youtube_comments_timed()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_ENGAGEMENT_P13N:
            return youtube_comments_engagement_p13n()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_LEGAL_TAKEOUT:
            return youtube_comments_legal_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_INDEXING:
            return youtube_comments_indexing()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_NEWEST_FIRST:
            return youtube_comments_newest_first()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENTS_BACKEND:
            return youtube_comments_backend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_SUBSCRIPTIONS_FEEDS:
            return youtube_subscriptions_feeds()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_COMMENT_API:
            return youtube_comment_api()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GHUB_COMMENTS:
            return ghub_comments()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_KEEP:
            return google_keep()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VEGA:
            return vega()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_REVIEWS:
            return social_reviews()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_MOVIES:
            return play_movies()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL:
            return gmail()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL_GO:
            return gmail_go()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HELPOUTS:
            return helpouts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MAPS:
            return maps()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MAPS_ENGINE_MOBILE:
            return maps_engine_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CALENDAR:
            return calendar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_NEWSSTAND:
            return play_newsstand()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FITNESS:
            return fitness()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WEAR_HEALTH:
            return wear_health()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WEAR_HEALTH_PROVISIONING:
            return wear_health_provisioning()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_BOOKS:
            return play_books()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INSTORE:
            return instore()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_MUSIC:
            return play_music()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_CHROME:
            return google_chrome()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOCATION_FLARE:
            return location_flare()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NEWS_WEATHER:
            return news_weather()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROMOTED_POSTS:
            return promoted_posts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUD_PRINT:
            return cloud_print()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUD_DEVICES:
            return cloud_devices()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CPANEL:
            return cpanel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DRIVE:
            return drive()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLASSROOM:
            return classroom()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STORIES:
            return stories()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_ANALYTICS:
            return google_analytics()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOCATION_SAMPLE:
            return location_sample()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BIGTOP:
            return bigtop()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_CAST:
            return google_cast()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AUTHZEN:
            return authzen()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PARENTS:
            return parents()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SEARCH:
            return search()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NEWS:
            return news()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DOCS:
            return docs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS:
            return photos()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_TAKEOUT:
            return photos_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_ABUSE:
            return photos_abuse()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SIMBA_MOBILE:
            return simba_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_JOBS:
            return google_jobs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUD_PLATFORM:
            return cloud_platform()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUD_PLATFORM_WEB:
            return cloud_platform_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FIREFOX_BROWSER:
            return firefox_browser()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOVIEMAKER:
            return moviemaker()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOVIEMAKER_PHOTOS:
            return moviemaker_photos()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_STARS:
            return google_stars()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SNAPSEED:
            return snapseed()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BLOGGER:
            return blogger()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DEVICE_POLICY:
            return device_policy()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DOUBLECLICK_CREATIVE_PREVIEW:
            return doubleclick_creative_preview()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UNICORN:
            return unicorn()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADWORDS_MOBILE:
            return adwords_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FAMILY_COMPASS:
            return family_compass()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AUTH_GRANT_CREDENTIAL:
            return auth_grant_credential()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HALLWAY:
            return hallway()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FAMILY_CAMERA:
            return family_camera()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ENDER:
            return ender()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MAPS_VIEWS:
            return maps_views()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TABLESCAPE:
            return tablescape()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOPAZ:
            return topaz()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FIBER:
            return fiber()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ATARI:
            return atari()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RIDEMATCH:
            return ridematch()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMONEY:
            return gmoney()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_EXPRESS:
            return google_express()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONSUMER_PHOTO_EDITOR:
            return consumer_photo_editor()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.JETSTREAM:
            return jetstream()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_SERENDIPITY:
            return social_serendipity()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONE_TODAY:
            return one_today()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROFILES:
            return profiles()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_POLLS:
            return social_polls()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPACES:
            return spaces()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADWORDS_EXPRESS:
            return adwords_express()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.IDENTITY:
            return identity()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.IDENTITY_FRONTEND_VISUAL_ELEMENTS:
            return identity_frontend_visual_elements()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_BACKSTAGE:
            return youtube_backstage()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_BACKSTAGE_ADMIN:
            return youtube_backstage_admin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_UNPLUGGED:
            return youtube_unplugged()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_MUSIC:
            return youtube_music()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HUB:
            return hub()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_EDU_PROVISIONING:
            return android_edu_provisioning()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_WEAR:
            return android_wear()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHROMECAST:
            return chromecast()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONTHEGO:
            return onthego()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADSENSE:
            return adsense()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROJECT_FI:
            return project_fi()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.JAM:
            return jam()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HUDDLE:
            return huddle()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CAR_APP:
            return car_app()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TAILORMADE:
            return tailormade()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ACTIVITY_LOG:
            return activity_log()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPACES_ACTIVITY_LOG:
            return spaces_activity_log()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_ACTIVITY_LOG:
            return photos_activity_log()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEMEGEN:
            return memegen()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIETY:
            return society()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIETY_CHAT:
            return society_chat()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HIGHLIGHT:
            return highlight()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_LIVE:
            return youtube_live()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_LIVE_ACTIVITY_LOG:
            return youtube_live_activity_log()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_LIVE_TAKEOUT:
            return youtube_live_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CARDBOARD_CAMERA:
            return cardboard_camera()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_DEVELOPER_CONSOLE:
            return play_developer_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MIXX:
            return mixx()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHROME_REMOTE_DESKTOP:
            return chrome_remote_desktop()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HOT_LANE:
            return hot_lane()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONTACTS:
            return contacts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONTACTSHEET:
            return contactsheet()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HOVERCARD:
            return hovercard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DORY:
            return dory()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPECTRUM:
            return spectrum()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DYNAMITE:
            return dynamite()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_USER_HUB:
            return dasher_user_hub()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CULTURAL:
            return cultural()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BOOND:
            return boond()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EXPEDITIONS:
            return expeditions()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTO_ALBUM_ARCHIVE:
            return photo_album_archive()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GAMMAGO:
            return gammago()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FIREBALL:
            return fireball()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SUPPLY_CHAIN_CENTRAL:
            return supply_chain_central()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA:
            return paisa()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SANDCLOCK:
            return sandclock()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ACCOUNT_SETTINGS_MOBILE:
            return account_settings_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_VOICE:
            return google_voice()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WING_MARKETPLACE:
            return wing_marketplace()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHIME:
            return chime()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LIFESCIENCE_FRONTENDS:
            return lifescience_frontends()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WYLO_TODAY:
            return wylo_today()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NAKSHA_CONSUMER:
            return naksha_consumer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ENTERPRISE_ENROLLMENT:
            return enterprise_enrollment()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.IMPROV:
            return improv()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRANSLATE:
            return translate()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_ENGAGE:
            return social_engage()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CORPCAM:
            return corpcam()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_CONTACTS:
            return android_contacts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CURATOR:
            return curator()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL_BOOKING:
            return travel_booking()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_DISCOVERY:
            return social_discovery()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPOST:
            return gpost()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAIDTASKS:
            return paidtasks()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PRIMER:
            return primer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOCAL_DISCOVERY:
            return local_discovery()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BASELINE:
            return baseline()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.QUARTZ:
            return quartz()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DPANEL:
            return dpanel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRIPS:
            return trips()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HOME_SERVICES:
            return home_services()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIALGOOD:
            return socialgood()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOUPE:
            return loupe()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UGC_LIVE_COMMENTS:
            return ugc_live_comments()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FAMILY_LINK:
            return family_link()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.G3DOC:
            return g3doc()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOMA:
            return moma()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_ADMIN_CONSOLE:
            return dasher_admin_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_COMMERCE_CONSOLE:
            return dasher_commerce_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL_VACATIONS:
            return travel_vacations()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRENDS:
            return trends()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TASKS:
            return tasks()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIMES:
            return vimes()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SECURITY_EVENT_MANAGER:
            return security_event_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VR_EVA:
            return vr_eva()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MINDSEARCH:
            return mindsearch()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MINDSEARCH_ADMIN:
            return mindsearch_admin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_AUTO:
            return android_auto()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUDCAST_TEXTCHAT:
            return cloudcast_textchat()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.APPS_ASSISTANT_OVERLAY:
            return apps_assistant_overlay()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SEARCH_CONSOLE:
            return search_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHROME_WEB_STORE:
            return chrome_web_store()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SAVE:
            return save()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOOD_ORDERING:
            return food_ordering()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_RECOVERY:
            return social_recovery()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_ONBOARD_WEB:
            return android_onboard_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WEAR_HOME:
            return wear_home()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FACT_CHECK_EXPLORER:
            return fact_check_explorer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ALLO:
            return allo()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FAMILY_LINK_HELPER:
            return family_link_helper()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROXY_GAL_PROVIDER:
            return proxy_gal_provider()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEGOOGLE:
            return onegoogle()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEGOOGLE_ASYNC:
            return onegoogle_async()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WICKED:
            return wicked()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHEETS:
            return sheets()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SLIDES:
            return slides()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_EXPLORE_WEB:
            return assistant_explore_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_SETTINGS_WEB_UI:
            return assistant_settings_web_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_DIALER:
            return android_dialer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KLOPFKLOPF:
            return klopfklopf()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LAGEPLAN:
            return lageplan()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SCIENCE_JOURNAL:
            return science_journal()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HIRE:
            return hire()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ZANDRIA:
            return zandria()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_RESELLER_FRONTEND:
            return dasher_reseller_frontend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ZOOMSIGHTS:
            return zoomsights()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UGC_LIVE_COMMENTS_TAKEOUT:
            return ugc_live_comments_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GUARDIAN:
            return guardian()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GUARDIAN_CORP:
            return guardian_corp()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_MY_BUSINESS:
            return google_my_business()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PRESTO_ALP:
            return presto_alp()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PRESTO_FE:
            return presto_fe()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KIDS_HOME:
            return kids_home()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.OPA:
            return opa()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SUBSCRIBEWITHGOOGLE_CLIENT:
            return subscribewithgoogle_client()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.REVEAL:
            return reveal()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_NATIVE_ONBOARDING:
            return android_native_onboarding()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AMP_ACTIONS:
            return amp_actions()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPOT:
            return spot()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEDICAL_SCRIBE:
            return medical_scribe()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEDICAL_SCRIBE_TASKING:
            return medical_scribe_tasking()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_RULES_FRONTEND:
            return dasher_rules_frontend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_TV_LAUNCHERX:
            return android_tv_launcherx()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_TV_SETUP_WIZARD:
            return android_tv_setup_wizard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOS_LIVE_COMMENTS:
            return sos_live_comments()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMAIL_LOCKER_UI:
            return gmail_locker_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.POLYGLOT:
            return polyglot()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLX:
            return plx()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GROUPS_UI:
            return groups_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MSV:
            return msv()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WOLVERINE:
            return wolverine()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MIC:
            return mic()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FORMS:
            return forms()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ARCORE:
            return arcore()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_EMERGENCY:
            return android_emergency()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LENSLET:
            return lenslet()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEDICAL_LABELING:
            return medical_labeling()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.G_SUITE_ADD_ONS:
            return g_suite_add_ons()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOCATION_HISTORY_CONSENT_ANDROID_LIBRARY:
            return location_history_consent_android_library()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_WEB5:
            return payments_web5()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.APPS_PLATFORM_CONSOLE:
            return apps_platform_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INTROSPECT:
            return introspect()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NGA:
            return nga()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SUPPLY_CHAIN_HW_CHP2:
            return supply_chain_hw_chp2()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DUC_COMPANION:
            return duc_companion()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AUTOMON:
            return automon()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TV_LIVE_COMMENTS:
            return tv_live_comments()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GUP_PEEPS:
            return gup_peeps()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOCUS_SYNC_ADAPTER_V1:
            return focus_sync_adapter_v1()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NOVA:
            return nova()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NOVA_STAGING:
            return nova_staging()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_DATA_CLASSIFICATION_FRONTEND:
            return dasher_data_classification_frontend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_ADMIN:
            return google_admin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MESSAGE_PROCESSOR:
            return message_processor()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EMAIL_PROCESSOR:
            return email_processor()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ENGAGE_PIPELINE:
            return engage_pipeline()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AUTO_DOC_PROBER:
            return auto_doc_prober()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DOC_PROBER:
            return doc_prober()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FRAMES_DELETE_SYNC:
            return frames_delete_sync()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EMBEDS_MIGRATION:
            return embeds_migration()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_REVIEWS_SYNC:
            return social_reviews_sync()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GUNS:
            return guns()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.POSTBOX_ONEOFF:
            return postbox_oneoff()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLUS_API_ONEOFF:
            return plus_api_oneoff()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA_ACTIVITY_POST_DELETE_SYNC:
            return stanza_activity_post_delete_sync()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GRAPH_PROBER:
            return graph_prober()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA_PERIODIC:
            return stanza_periodic()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MADISON_PERIODIC:
            return madison_periodic()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAPYRUS_PERIODIC:
            return papyrus_periodic()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_BACKEND:
            return photos_backend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.REDBOX_BACKEND:
            return redbox_backend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_FIFE:
            return photos_fife()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ABUSEIAM:
            return abuseiam()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ARES:
            return ares()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STREAM_INDEXING:
            return stream_indexing()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA_INDEXING:
            return stanza_indexing()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA:
            return stanza()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA_MOONSHINE_INDEXING:
            return stanza_moonshine_indexing()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STREAM_ACTIONS:
            return stream_actions()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STREAM_CONFIG:
            return stream_config()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STREAM_SERVICE:
            return stream_service()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STREAM_DELETE:
            return stream_delete()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KWYJIBO:
            return kwyjibo()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STANZA_TEST:
            return stanza_test()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TEST_APPLICATION:
            return test_application()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_ANNOTATION_SERVICE:
            return social_annotation_service()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANNOTATION_SERVICE_STANZA_LISTENER:
            return annotation_service_stanza_listener()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SBE_PLAYGROUND:
            return sbe_playground()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EXPO:
            return expo()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_VR_HOME:
            return android_vr_home()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_BLARNEY_STONE:
            return youtube_blarney_stone()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_EVENTS:
            return social_events()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EMERGENCY_ASSIST:
            return emergency_assist()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADS_INTEGRITY_ENFORCER:
            return ads_integrity_enforcer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADS_INTEGRITY_ENFORCEMENT_MANAGER:
            return ads_integrity_enforcement_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADS_INTEGRITY_EXPLORER:
            return ads_integrity_explorer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADS_INTEGRITY_REVIEWER:
            return ads_integrity_reviewer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_COLLEXION_PIPELINE:
            return gplus_collexion_pipeline()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_OFFLINE:
            return gplus_offline()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAPYRUS:
            return papyrus()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_ADMIN:
            return youtube_admin()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_ADMIN_REVIEW_QUEUE_PACING:
            return youtube_admin_review_queue_pacing()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_TNS_VERTICAL_MANAGER:
            return youtube_tns_vertical_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_DECIDER:
            return youtube_decider()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_TNS_ACTION:
            return youtube_tns_action()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_EXTERNAL_LINKS:
            return youtube_external_links()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FOCUS_BACKEND_BATCH:
            return focus_backend_batch()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TEAMSPACES:
            return teamspaces()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_OPA:
            return assistant_opa()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRASNLATION_MEMORY_MANAGER:
            return trasnlation_memory_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.THREADIT:
            return threadit()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RESOURCE_SYMPHONY:
            return resource_symphony()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.L10N_INFRA_SHARED:
            return l10n_infra_shared()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WORK_TRACKER:
            return work_tracker()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ARIANE:
            return ariane()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.COLAB_INTERNAL:
            return colab_internal()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.COLAB_EXTERNAL:
            return colab_external()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TALENT_GROW:
            return talent_grow()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ROCKET_LABS:
            return rocket_labs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MY_GOOGLE_FAMILIES:
            return my_google_families()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DATA_STUDIO:
            return data_studio()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LEGAL_CONTRACTS:
            return legal_contracts()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BRIEF:
            return brief()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HARDWARE_MFG_DATA_VENUS:
            return hardware_mfg_data_venus()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BETTERBUG:
            return betterbug()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DCMS:
            return dcms()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PLAY_BOOKS_PUBENG:
            return play_books_pubeng()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YAQS:
            return yaqs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROSPER:
            return prosper()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CAMPAIGN_AUTOMATION_TOOL:
            return campaign_automation_tool()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HIRING:
            return hiring()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DATACENTER_SOFTWARE:
            return datacenter_software()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MARKETING_WORKFLOWS:
            return marketing_workflows()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_PARENT_TOOLS:
            return youtube_parent_tools()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RELIABILITY_INSIGHTS_PST:
            return reliability_insights_pst()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CUSTOMER_CARE_PORTAL:
            return customer_care_portal()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FUSION:
            return fusion()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PRODUCTION2020UIE:
            return production2020uie()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPEAKEASY:
            return speakeasy()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPAY_RELEASE_OPS:
            return gpay_release_ops()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SKILLSSTACK:
            return skillsstack()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WHOSTORY:
            return whostory()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BETTANY:
            return bettany()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BASECAMP:
            return basecamp()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CULTURE_EVENTS_CALENDAR:
            return culture_events_calendar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DATABRIDGE_CONSOLE:
            return databridge_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.COMMSTAR:
            return commstar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CDDB:
            return cddb()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MONOSPACE:
            return monospace()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MY_ACCOUNT:
            return my_account()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NUDGEIT_CAMPAIGN_MANAGER:
            return nudgeit_campaign_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DECS:
            return decs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GSOX_MOCHI:
            return gsox_mochi()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PMW_TI:
            return pmw_ti()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ACCESSIBILITY_TRACKER:
            return accessibility_tracker()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DUCKIEWEB:
            return duckieweb()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MATTERSPACE:
            return matterspace()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WAYMO_TRIAGE_TOOLING:
            return waymo_triage_tooling()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TWENTYPERCENT_JOBPOSTINGS:
            return twentypercent_jobpostings()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ENGAGEMENTS:
            return engagements()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUDCONNECT:
            return cloudconnect()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PERSONAL_AGENT:
            return personal_agent()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOBILE_HARNESS:
            return mobile_harness()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LOOKER_STUDIO_PRO:
            return looker_studio_pro()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SUPPORT_CLASSIFICATION_UI:
            return support_classification_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NOTEBOOKLM:
            return notebooklm()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ZOMBIE_CLOUD:
            return zombie_cloud()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RELATIONSHIPS:
            return relationships()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.APPS_WORKFLOW:
            return apps_workflow()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DEPRECATED_QUICKSTART_FLUME:
            return deprecated_quickstart_flume()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DUO_CLIENT:
            return duo_client()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ALBERT:
            return albert()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PEOPLE_PLAYGROUND:
            return people_playground()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GPLUS_POST_RECOMMENDER:
            return gplus_post_recommender()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.IMAGES:
            return images()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_STORE:
            return google_store()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GCONNECT_MUSTARD:
            return gconnect_mustard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MADDEN:
            return madden()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MOBDOG:
            return mobdog()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GBOARD:
            return gboard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RECORDER:
            return recorder()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UNMAPPED_LEGACY_GPLUS_SOURCE:
            return unmapped_legacy_gplus_source()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PODIUM:
            return podium()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GSA_FUSE:
            return gsa_fuse()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HONEYPHISH:
            return honeyphish()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SOCIAL_ANNOTATION_SERVICE_BACKFILL:
            return social_annotation_service_backfill()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONTACT_HR:
            return contact_hr()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_WANDER:
            return paisa_wander()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NEXTGENRETAIL_SELF_ORDER:
            return nextgenretail_self_order()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UNSET_APPLICATION:
            return unset_application()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UNKNOWN_FIRST_PARTY_APPLICATION:
            return unknown_first_party_application()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WABEL:
            return wabel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT:
            return video_hangout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_LITE:
            return video_hangout_lite()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_GVC:
            return video_hangout_gvc()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_PRESENT:
            return video_hangout_present()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_HOA:
            return video_hangout_hoa()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_TEE:
            return video_hangout_tee()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_SDK:
            return video_hangout_sdk()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VIDEO_HANGOUT_ENVOY:
            return video_hangout_envoy()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BABEL:
            return babel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BABEL_NOVA:
            return babel_nova()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WABEL_MEDIACALL:
            return wabel_mediacall()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HANGOUT_START_PAGE:
            return hangout_start_page()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EXPRESS_LANE:
            return express_lane()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEETINGS_ANDROID:
            return meetings_android()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EXPRESS_LANE_BOQ:
            return express_lane_boq()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RTC_FLEET_MGMT:
            return rtc_fleet_mgmt()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.STAX:
            return stax()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RIGEL:
            return rigel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_SCANNER:
            return photos_scanner()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_LIBRARY_API:
            return photos_library_api()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_PARTNER_API:
            return photos_partner_api()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VAULT:
            return vault()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROF:
            return prof()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL:
            return total()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_ZERO_PARTY:
            return total_zero_party()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_FIRST_PARTY:
            return total_first_party()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_THIRD_PARTY:
            return total_third_party()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_INTERNAL:
            return total_internal()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_UNKNOWN:
            return total_unknown()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_MINUS_YOUTUBE:
            return total_minus_youtube()
        if (
            self
            is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_FIRST_PARTY_WITH_PRIMARY_INTENT_TO_SHARE_TO_GPLUS
        ):
            return total_first_party_with_primary_intent_to_share_to_gplus()
        if (
            self
            is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_FIRST_PARTY_WITH_SECONDARY_INTENT_TO_SHARE_TO_GPLUS
        ):
            return total_first_party_with_secondary_intent_to_share_to_gplus()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_GPLUS:
            return total_gplus()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOTAL_SOCIAL_APPS:
            return total_social_apps()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CROWD_COMPUTE:
            return crowd_compute()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KHAZANA:
            return khazana()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LIGHTER_GMM:
            return lighter_gmm()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LIGHTER_GMB:
            return lighter_gmb()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MYACTIVITY:
            return myactivity()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BLOG_COMPASS:
            return blog_compass()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONCORD:
            return concord()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NAVSTAR:
            return navstar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SETTINGS_INTELLIGENCE:
            return settings_intelligence()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TOPAZ_TEAMS:
            return topaz_teams()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GEMAGENT:
            return gemagent()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DUMBLEDORE:
            return dumbledore()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_ONE:
            return google_one()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NBU_GCONNECT_KIMCHI:
            return nbu_gconnect_kimchi()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FASTDASH:
            return fastdash()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AQUARIUS_LAPIS:
            return aquarius_lapis()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_REPORTING:
            return dasher_reporting()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GCONNECT_PICARD:
            return gconnect_picard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_JACQUARD:
            return google_jacquard()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_GO:
            return google_go()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BUGANIZER:
            return buganizer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DOCOS_MENTIONS:
            return docos_mentions()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRIX_WAFFLE:
            return trix_waffle()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHARE_SERVICE:
            return share_service()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_SAFETY:
            return android_safety()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CLOUDCAST_TEXTCHAT_TAKEOUT:
            return cloudcast_textchat_takeout()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_GO:
            return assistant_go()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FLOURISH:
            return flourish()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ALECS:
            return alecs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NANDHI:
            return nandhi()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GOOGLE_RECORDER:
            return google_recorder()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CONTACT_STORE:
            return contact_store()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PROFILE_CARD:
            return profile_card()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ESPRESSO:
            return espresso()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PEOPLE_COMPANION:
            return people_companion()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_GO:
            return photos_go()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YETI:
            return yeti()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BLOOM:
            return bloom()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FIELD_OFFICER:
            return field_officer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.URBAN_MOBILITY:
            return urban_mobility()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FAMILYCARE:
            return familycare()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INTUITIVE_PLATFORM:
            return intuitive_platform()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NBU_CRICKET_WORLD_CUP:
            return nbu_cricket_world_cup()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INTEGRATION_PLATFORM:
            return integration_platform()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CROS_SCALING_STAGING:
            return cros_scaling_staging()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CROS_SCALING_PROD:
            return cros_scaling_prod()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_PROACTIVE_SUGGESTIONS:
            return assistant_proactive_suggestions()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PRIVACY_ONE:
            return privacy_one()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_MERCHANT:
            return paisa_merchant()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTJS:
            return assistjs()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL_HOTELIER:
            return travel_hotelier()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PHOTOS_KINDYGRAM:
            return photos_kindygram()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANDROID_MESSAGES:
            return android_messages()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL_HOTEL_EDITOR:
            return travel_hotel_editor()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VISTAAR:
            return vistaar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VISTAAR_DEV:
            return vistaar_dev()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GSUITE_GROWTH:
            return gsuite_growth()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ELDAR:
            return eldar()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMB_ANDROID:
            return gmb_android()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHOPPING_LIST:
            return shopping_list()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EARTH:
            return earth()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_CREDIT_INSTANT_LOAN:
            return paisa_credit_instant_loan()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_GO_WEB:
            return assistant_go_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHOWTIME_EVENTS:
            return showtime_events()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KONARK:
            return konark()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.EXO_REFSERVER:
            return exo_refserver()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MONITORING_PLATFORM:
            return monitoring_platform()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AUTOCAP:
            return autocap()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_ORCHESTRATION:
            return payments_orchestration()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GMB_IOS:
            return gmb_ios()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_KAIOS:
            return assistant_kaios()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ADMOB_MOBILE:
            return admob_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SCREENERS:
            return screeners()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MILTON:
            return milton()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GHIRE:
            return ghire()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRANSLATE_COMMUNITY_UI:
            return translate_community_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ROAD_MAPPER:
            return road_mapper()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NEST:
            return nest()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ROLLOUTS_UI:
            return rollouts_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHOPPING_PROPERTY:
            return shopping_property()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SHOPPING_PROPERTY_NONPROD:
            return shopping_property_nonprod()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_VERTICALS_GAS:
            return payments_merchant_verticals_gas()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_MOVIES:
            return paisa_movies()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HUB_CALL:
            return hub_call()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WAYMO_SIMULATION_RESULTS:
            return waymo_simulation_results()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GSUITE_WORKFLOWS:
            return gsuite_workflows()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FINANCE_WORKFLOWS:
            return finance_workflows()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_VERTICALS_PARKING_UI:
            return payments_merchant_verticals_parking_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL:
            return travel()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GABBLE:
            return gabble()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.APPS_EDU:
            return apps_edu()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MYFI:
            return myfi()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CHOMCHOM:
            return chomchom()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_TOOLCHAIN:
            return assistant_toolchain()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_ANSIBLE:
            return youtube_ansible()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_CI_KAPLA:
            return youtube_ci_kapla()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GANTRY:
            return gantry()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_CONSOLE:
            return payments_merchant_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPLINTER:
            return splinter()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KINTARO:
            return kintaro()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MDM_ADMIN_CONSOLE:
            return mdm_admin_console()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_CONSUMER_CORE:
            return payments_consumer_core()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INCIDENT_MANAGEMENT:
            return incident_management()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEGOOGLE_MOBILE:
            return onegoogle_mobile()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ANURA:
            return anura()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FINANCE_FGC:
            return finance_fgc()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PODCASTS_MANAGER:
            return podcasts_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FILES:
            return files()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_POST_API:
            return youtube_post_api()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GSUITE_HUB:
            return gsuite_hub()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TV_LAUNCHER:
            return tv_launcher()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAIDTASKS_FRONTEND:
            return paidtasks_frontend()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONE_REVIEWER_TOOL:
            return one_reviewer_tool()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEET_QUALITY_TOOL:
            return meet_quality_tool()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRAVEL_PLANNING:
            return travel_planning()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MEET:
            return meet()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_FOOD:
            return paisa_food()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TINYTASK_TASKER:
            return tinytask_tasker()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FIELDOFFICER:
            return fieldofficer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.LENS_WEB:
            return lens_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HERALD:
            return herald()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_MICROAPPS_WEB:
            return paisa_microapps_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BUG_OBSERVER:
            return bug_observer()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ATLAS:
            return atlas()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DHARMA:
            return dharma()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SNIPIT:
            return snipit()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PREMIUM_ASSISTANT:
            return premium_assistant()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEREVIEWERTOOL:
            return onereviewertool()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.CORONADO:
            return coronado()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SYSTEM1:
            return system1()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PUMICE:
            return pumice()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BACKLIGHT:
            return backlight()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.GLOSSARY_MANAGER:
            return glossary_manager()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.UPGRADEPARTY:
            return upgradeparty()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ONEDEV_WORKFLOW:
            return onedev_workflow()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AVALANCHE:
            return avalanche()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.KORMO_SEEKER:
            return kormo_seeker()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.ASSISTANT_PROFILE_YOURPEOPLE:
            return assistant_profile_yourpeople()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SMART_DISPLAY_WEB:
            return smart_display_web()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DESKBOOKING:
            return deskbooking()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_VERTICALS_FOOD:
            return payments_merchant_verticals_food()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.VALUABLES_MERCHANT_CENTER:
            return valuables_merchant_center()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.OFFSEC:
            return offsec()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SCHEDULE:
            return schedule()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAISA_SOCIAL_CAMPAIGNS:
            return paisa_social_campaigns()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.WORDFLOW:
            return wordflow()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HEALTH_PLANFORCARE:
            return health_planforcare()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DEEPMIND_ALPHASCHEDULE:
            return deepmind_alphaschedule()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.HOOLICHAT_UI:
            return hoolichat_ui()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.YOUTUBE_CREATOR_STUDIO:
            return youtube_creator_studio()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.BRICKS:
            return bricks()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_DATA_BUSINESS_INSIGHT:
            return payments_merchant_data_business_insight()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.RECALL:
            return recall()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.NEST_GREENENERGY:
            return nest_greenenergy()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.FRAP:
            return frap()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PAYMENTS_MERCHANT_VERTICALS_GROCERY:
            return payments_merchant_verticals_grocery()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.REVIEWS_WIDGET_API:
            return reviews_widget_api()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.INCIDENTFLOW:
            return incidentflow()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.AREA120PROMODAY:
            return area120promoday()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.PINPOINT:
            return pinpoint()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.TRANSCONSOLE:
            return transconsole()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.MARKETPLACE:
            return marketplace()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.SPORK:
            return spork()
        if self is PeoplestackFlexorgsProtoInternalExternalApplication.DASHER_SUSTAINABILITY:
            return dasher_sustainability()
