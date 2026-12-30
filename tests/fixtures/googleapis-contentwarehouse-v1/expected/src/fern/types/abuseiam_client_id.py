

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamClientId(enum.StrEnum):
    ABUSE_TEAM = "ABUSE_TEAM"
    SQE = "SQE"
    SEARCH = "SEARCH"
    POSTINI = "POSTINI"
    BLOGGER = "BLOGGER"
    ORKUT = "ORKUT"
    ZIPIT = "ZIPIT"
    GROUPS = "GROUPS"
    RIPTIDE = "RIPTIDE"
    GADGETS = "GADGETS"
    SITES = "SITES"
    READER = "READER"
    DOCS = "DOCS"
    U2U = "U2U"
    YOUTUBE = "YOUTUBE"
    POPTART = "POPTART"
    COSMO = "COSMO"
    PROFILES = "PROFILES"
    KNOL = "KNOL"
    SKETCHUP = "SKETCHUP"
    CALENDAR = "CALENDAR"
    HOTSHOTS = "HOTSHOTS"
    TRIKI = "TRIKI"
    MAPS = "MAPS"
    COMMUNITY_TRANSLATION = "COMMUNITY_TRANSLATION"
    WRITELY = "WRITELY"
    SPREADSHEET_FORM = "SPREADSHEET_FORM"
    SPREADSHEET = "SPREADSHEET"
    EXPLORER = "EXPLORER"
    FINANCE = "FINANCE"
    GMR = "GMR"
    LAIBA = "LAIBA"
    CONFUCIUS = "CONFUCIUS"
    PRESENTATION = "PRESENTATION"
    CHROME_EXTENSION = "CHROME_EXTENSION"
    WENDA = "WENDA"
    TACOTOWN = "TACOTOWN"
    KRAKEN = "KRAKEN"
    URL_SHORTENER = "URL_SHORTENER"
    WAREHOUSE = "WAREHOUSE"
    ANDROID_VM = "ANDROID_VM"
    CODESITE = "CODESITE"
    FRIEND_CONNECT = "FRIEND_CONNECT"
    GEOWIKI = "GEOWIKI"
    GOOGLE_LABS = "GOOGLE_LABS"
    HELP_CENTER = "HELP_CENTER"
    SEARCHWIKI = "SEARCHWIKI"
    SIDEWIKI = "SIDEWIKI"
    TOPIC_SEARCH = "TOPIC_SEARCH"
    VIDEO = "VIDEO"
    GOOGLEBASE = "GOOGLEBASE"
    FEEDBURNER = "FEEDBURNER"
    PUBLISHER_QUALITY = "PUBLISHER_QUALITY"
    NOTEBOOK = "NOTEBOOK"
    SMARTLISTS = "SMARTLISTS"
    ENTERPRISE_MARKETPLACE = "ENTERPRISE_MARKETPLACE"
    BOOKS = "BOOKS"
    IGOOGLE = "IGOOGLE"
    USENET = "USENET"
    TRANSLATE = "TRANSLATE"
    PERFECT_STREAM = "PERFECT_STREAM"
    PHOTOS = "PHOTOS"
    AFMA = "AFMA"
    LIKES = "LIKES"
    QUESTIONS = "QUESTIONS"
    SKYJAM = "SKYJAM"
    MIC = "MIC"
    ANDROID_MARKET = "ANDROID_MARKET"
    CHROME_WEBSTORE = "CHROME_WEBSTORE"
    FINSKY = "FINSKY"
    BARNOWL = "BARNOWL"
    STREET_VIEW = "STREET_VIEW"
    ADCONNECT = "ADCONNECT"
    ES = "ES"
    HELLO = "HELLO"
    TRADER = "TRADER"
    SCHEMER = "SCHEMER"
    ANDROID = "ANDROID"
    MINE = "MINE"
    GAIA = "GAIA"
    GOGGLES = "GOGGLES"
    SIGNUP = "SIGNUP"
    BABEL = "BABEL"
    CHECKOUT = "CHECKOUT"
    TASTEMAKER = "TASTEMAKER"
    STRATUS = "STRATUS"
    DRAGONFLY = "DRAGONFLY"
    APIARY = "APIARY"
    CAROUSEL = "CAROUSEL"
    FOUNTAIN = "FOUNTAIN"
    GEOPIX = "GEOPIX"
    VILLAGE = "VILLAGE"
    KIX = "KIX"
    AMARNA = "AMARNA"
    GINKGO = "GINKGO"
    TEE = "TEE"
    SHOPPING = "SHOPPING"
    SLAM = "SLAM"
    APPENGINE = "APPENGINE"
    GUNS = "GUNS"
    CULTURAL = "CULTURAL"
    COMPUTEENGINE = "COMPUTEENGINE"
    BIGSTORE = "BIGSTORE"
    COPACABANA = "COPACABANA"
    ANALYTICS = "ANALYTICS"
    GRANDCENTRAL = "GRANDCENTRAL"
    GMAIL = "GMAIL"
    GLASS = "GLASS"
    CRISIS_RESPONSE = "CRISIS_RESPONSE"
    GJOBS = "GJOBS"
    HAZMAT = "HAZMAT"
    SAFE_BROWSING = "SAFE_BROWSING"
    CLOUD = "CLOUD"
    PANTHEON = "PANTHEON"
    CLUSTER = "CLUSTER"
    KEEP = "KEEP"
    APP_HISTORY = "APP_HISTORY"
    COMMERCIAL_ENTITY = "COMMERCIAL_ENTITY"
    ARES_DATA_PROVIDER = "ARES_DATA_PROVIDER"
    ARES_DATA_WRITER = "ARES_DATA_WRITER"
    BIZBUILDER = "BIZBUILDER"
    RITZ = "RITZ"
    POLLS = "POLLS"
    APPINVITE = "APPINVITE"

    def visit(
        self,
        abuse_team: typing.Callable[[], T_Result],
        sqe: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        postini: typing.Callable[[], T_Result],
        blogger: typing.Callable[[], T_Result],
        orkut: typing.Callable[[], T_Result],
        zipit: typing.Callable[[], T_Result],
        groups: typing.Callable[[], T_Result],
        riptide: typing.Callable[[], T_Result],
        gadgets: typing.Callable[[], T_Result],
        sites: typing.Callable[[], T_Result],
        reader: typing.Callable[[], T_Result],
        docs: typing.Callable[[], T_Result],
        u2u: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        poptart: typing.Callable[[], T_Result],
        cosmo: typing.Callable[[], T_Result],
        profiles: typing.Callable[[], T_Result],
        knol: typing.Callable[[], T_Result],
        sketchup: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        hotshots: typing.Callable[[], T_Result],
        triki: typing.Callable[[], T_Result],
        maps: typing.Callable[[], T_Result],
        community_translation: typing.Callable[[], T_Result],
        writely: typing.Callable[[], T_Result],
        spreadsheet_form: typing.Callable[[], T_Result],
        spreadsheet: typing.Callable[[], T_Result],
        explorer: typing.Callable[[], T_Result],
        finance: typing.Callable[[], T_Result],
        gmr: typing.Callable[[], T_Result],
        laiba: typing.Callable[[], T_Result],
        confucius: typing.Callable[[], T_Result],
        presentation: typing.Callable[[], T_Result],
        chrome_extension: typing.Callable[[], T_Result],
        wenda: typing.Callable[[], T_Result],
        tacotown: typing.Callable[[], T_Result],
        kraken: typing.Callable[[], T_Result],
        url_shortener: typing.Callable[[], T_Result],
        warehouse: typing.Callable[[], T_Result],
        android_vm: typing.Callable[[], T_Result],
        codesite: typing.Callable[[], T_Result],
        friend_connect: typing.Callable[[], T_Result],
        geowiki: typing.Callable[[], T_Result],
        google_labs: typing.Callable[[], T_Result],
        help_center: typing.Callable[[], T_Result],
        searchwiki: typing.Callable[[], T_Result],
        sidewiki: typing.Callable[[], T_Result],
        topic_search: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        googlebase: typing.Callable[[], T_Result],
        feedburner: typing.Callable[[], T_Result],
        publisher_quality: typing.Callable[[], T_Result],
        notebook: typing.Callable[[], T_Result],
        smartlists: typing.Callable[[], T_Result],
        enterprise_marketplace: typing.Callable[[], T_Result],
        books: typing.Callable[[], T_Result],
        igoogle: typing.Callable[[], T_Result],
        usenet: typing.Callable[[], T_Result],
        translate: typing.Callable[[], T_Result],
        perfect_stream: typing.Callable[[], T_Result],
        photos: typing.Callable[[], T_Result],
        afma: typing.Callable[[], T_Result],
        likes: typing.Callable[[], T_Result],
        questions: typing.Callable[[], T_Result],
        skyjam: typing.Callable[[], T_Result],
        mic: typing.Callable[[], T_Result],
        android_market: typing.Callable[[], T_Result],
        chrome_webstore: typing.Callable[[], T_Result],
        finsky: typing.Callable[[], T_Result],
        barnowl: typing.Callable[[], T_Result],
        street_view: typing.Callable[[], T_Result],
        adconnect: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        hello: typing.Callable[[], T_Result],
        trader: typing.Callable[[], T_Result],
        schemer: typing.Callable[[], T_Result],
        android: typing.Callable[[], T_Result],
        mine: typing.Callable[[], T_Result],
        gaia: typing.Callable[[], T_Result],
        goggles: typing.Callable[[], T_Result],
        signup: typing.Callable[[], T_Result],
        babel: typing.Callable[[], T_Result],
        checkout: typing.Callable[[], T_Result],
        tastemaker: typing.Callable[[], T_Result],
        stratus: typing.Callable[[], T_Result],
        dragonfly: typing.Callable[[], T_Result],
        apiary: typing.Callable[[], T_Result],
        carousel: typing.Callable[[], T_Result],
        fountain: typing.Callable[[], T_Result],
        geopix: typing.Callable[[], T_Result],
        village: typing.Callable[[], T_Result],
        kix: typing.Callable[[], T_Result],
        amarna: typing.Callable[[], T_Result],
        ginkgo: typing.Callable[[], T_Result],
        tee: typing.Callable[[], T_Result],
        shopping: typing.Callable[[], T_Result],
        slam: typing.Callable[[], T_Result],
        appengine: typing.Callable[[], T_Result],
        guns: typing.Callable[[], T_Result],
        cultural: typing.Callable[[], T_Result],
        computeengine: typing.Callable[[], T_Result],
        bigstore: typing.Callable[[], T_Result],
        copacabana: typing.Callable[[], T_Result],
        analytics: typing.Callable[[], T_Result],
        grandcentral: typing.Callable[[], T_Result],
        gmail: typing.Callable[[], T_Result],
        glass: typing.Callable[[], T_Result],
        crisis_response: typing.Callable[[], T_Result],
        gjobs: typing.Callable[[], T_Result],
        hazmat: typing.Callable[[], T_Result],
        safe_browsing: typing.Callable[[], T_Result],
        cloud: typing.Callable[[], T_Result],
        pantheon: typing.Callable[[], T_Result],
        cluster: typing.Callable[[], T_Result],
        keep: typing.Callable[[], T_Result],
        app_history: typing.Callable[[], T_Result],
        commercial_entity: typing.Callable[[], T_Result],
        ares_data_provider: typing.Callable[[], T_Result],
        ares_data_writer: typing.Callable[[], T_Result],
        bizbuilder: typing.Callable[[], T_Result],
        ritz: typing.Callable[[], T_Result],
        polls: typing.Callable[[], T_Result],
        appinvite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamClientId.ABUSE_TEAM:
            return abuse_team()
        if self is AbuseiamClientId.SQE:
            return sqe()
        if self is AbuseiamClientId.SEARCH:
            return search()
        if self is AbuseiamClientId.POSTINI:
            return postini()
        if self is AbuseiamClientId.BLOGGER:
            return blogger()
        if self is AbuseiamClientId.ORKUT:
            return orkut()
        if self is AbuseiamClientId.ZIPIT:
            return zipit()
        if self is AbuseiamClientId.GROUPS:
            return groups()
        if self is AbuseiamClientId.RIPTIDE:
            return riptide()
        if self is AbuseiamClientId.GADGETS:
            return gadgets()
        if self is AbuseiamClientId.SITES:
            return sites()
        if self is AbuseiamClientId.READER:
            return reader()
        if self is AbuseiamClientId.DOCS:
            return docs()
        if self is AbuseiamClientId.U2U:
            return u2u()
        if self is AbuseiamClientId.YOUTUBE:
            return youtube()
        if self is AbuseiamClientId.POPTART:
            return poptart()
        if self is AbuseiamClientId.COSMO:
            return cosmo()
        if self is AbuseiamClientId.PROFILES:
            return profiles()
        if self is AbuseiamClientId.KNOL:
            return knol()
        if self is AbuseiamClientId.SKETCHUP:
            return sketchup()
        if self is AbuseiamClientId.CALENDAR:
            return calendar()
        if self is AbuseiamClientId.HOTSHOTS:
            return hotshots()
        if self is AbuseiamClientId.TRIKI:
            return triki()
        if self is AbuseiamClientId.MAPS:
            return maps()
        if self is AbuseiamClientId.COMMUNITY_TRANSLATION:
            return community_translation()
        if self is AbuseiamClientId.WRITELY:
            return writely()
        if self is AbuseiamClientId.SPREADSHEET_FORM:
            return spreadsheet_form()
        if self is AbuseiamClientId.SPREADSHEET:
            return spreadsheet()
        if self is AbuseiamClientId.EXPLORER:
            return explorer()
        if self is AbuseiamClientId.FINANCE:
            return finance()
        if self is AbuseiamClientId.GMR:
            return gmr()
        if self is AbuseiamClientId.LAIBA:
            return laiba()
        if self is AbuseiamClientId.CONFUCIUS:
            return confucius()
        if self is AbuseiamClientId.PRESENTATION:
            return presentation()
        if self is AbuseiamClientId.CHROME_EXTENSION:
            return chrome_extension()
        if self is AbuseiamClientId.WENDA:
            return wenda()
        if self is AbuseiamClientId.TACOTOWN:
            return tacotown()
        if self is AbuseiamClientId.KRAKEN:
            return kraken()
        if self is AbuseiamClientId.URL_SHORTENER:
            return url_shortener()
        if self is AbuseiamClientId.WAREHOUSE:
            return warehouse()
        if self is AbuseiamClientId.ANDROID_VM:
            return android_vm()
        if self is AbuseiamClientId.CODESITE:
            return codesite()
        if self is AbuseiamClientId.FRIEND_CONNECT:
            return friend_connect()
        if self is AbuseiamClientId.GEOWIKI:
            return geowiki()
        if self is AbuseiamClientId.GOOGLE_LABS:
            return google_labs()
        if self is AbuseiamClientId.HELP_CENTER:
            return help_center()
        if self is AbuseiamClientId.SEARCHWIKI:
            return searchwiki()
        if self is AbuseiamClientId.SIDEWIKI:
            return sidewiki()
        if self is AbuseiamClientId.TOPIC_SEARCH:
            return topic_search()
        if self is AbuseiamClientId.VIDEO:
            return video()
        if self is AbuseiamClientId.GOOGLEBASE:
            return googlebase()
        if self is AbuseiamClientId.FEEDBURNER:
            return feedburner()
        if self is AbuseiamClientId.PUBLISHER_QUALITY:
            return publisher_quality()
        if self is AbuseiamClientId.NOTEBOOK:
            return notebook()
        if self is AbuseiamClientId.SMARTLISTS:
            return smartlists()
        if self is AbuseiamClientId.ENTERPRISE_MARKETPLACE:
            return enterprise_marketplace()
        if self is AbuseiamClientId.BOOKS:
            return books()
        if self is AbuseiamClientId.IGOOGLE:
            return igoogle()
        if self is AbuseiamClientId.USENET:
            return usenet()
        if self is AbuseiamClientId.TRANSLATE:
            return translate()
        if self is AbuseiamClientId.PERFECT_STREAM:
            return perfect_stream()
        if self is AbuseiamClientId.PHOTOS:
            return photos()
        if self is AbuseiamClientId.AFMA:
            return afma()
        if self is AbuseiamClientId.LIKES:
            return likes()
        if self is AbuseiamClientId.QUESTIONS:
            return questions()
        if self is AbuseiamClientId.SKYJAM:
            return skyjam()
        if self is AbuseiamClientId.MIC:
            return mic()
        if self is AbuseiamClientId.ANDROID_MARKET:
            return android_market()
        if self is AbuseiamClientId.CHROME_WEBSTORE:
            return chrome_webstore()
        if self is AbuseiamClientId.FINSKY:
            return finsky()
        if self is AbuseiamClientId.BARNOWL:
            return barnowl()
        if self is AbuseiamClientId.STREET_VIEW:
            return street_view()
        if self is AbuseiamClientId.ADCONNECT:
            return adconnect()
        if self is AbuseiamClientId.ES:
            return es()
        if self is AbuseiamClientId.HELLO:
            return hello()
        if self is AbuseiamClientId.TRADER:
            return trader()
        if self is AbuseiamClientId.SCHEMER:
            return schemer()
        if self is AbuseiamClientId.ANDROID:
            return android()
        if self is AbuseiamClientId.MINE:
            return mine()
        if self is AbuseiamClientId.GAIA:
            return gaia()
        if self is AbuseiamClientId.GOGGLES:
            return goggles()
        if self is AbuseiamClientId.SIGNUP:
            return signup()
        if self is AbuseiamClientId.BABEL:
            return babel()
        if self is AbuseiamClientId.CHECKOUT:
            return checkout()
        if self is AbuseiamClientId.TASTEMAKER:
            return tastemaker()
        if self is AbuseiamClientId.STRATUS:
            return stratus()
        if self is AbuseiamClientId.DRAGONFLY:
            return dragonfly()
        if self is AbuseiamClientId.APIARY:
            return apiary()
        if self is AbuseiamClientId.CAROUSEL:
            return carousel()
        if self is AbuseiamClientId.FOUNTAIN:
            return fountain()
        if self is AbuseiamClientId.GEOPIX:
            return geopix()
        if self is AbuseiamClientId.VILLAGE:
            return village()
        if self is AbuseiamClientId.KIX:
            return kix()
        if self is AbuseiamClientId.AMARNA:
            return amarna()
        if self is AbuseiamClientId.GINKGO:
            return ginkgo()
        if self is AbuseiamClientId.TEE:
            return tee()
        if self is AbuseiamClientId.SHOPPING:
            return shopping()
        if self is AbuseiamClientId.SLAM:
            return slam()
        if self is AbuseiamClientId.APPENGINE:
            return appengine()
        if self is AbuseiamClientId.GUNS:
            return guns()
        if self is AbuseiamClientId.CULTURAL:
            return cultural()
        if self is AbuseiamClientId.COMPUTEENGINE:
            return computeengine()
        if self is AbuseiamClientId.BIGSTORE:
            return bigstore()
        if self is AbuseiamClientId.COPACABANA:
            return copacabana()
        if self is AbuseiamClientId.ANALYTICS:
            return analytics()
        if self is AbuseiamClientId.GRANDCENTRAL:
            return grandcentral()
        if self is AbuseiamClientId.GMAIL:
            return gmail()
        if self is AbuseiamClientId.GLASS:
            return glass()
        if self is AbuseiamClientId.CRISIS_RESPONSE:
            return crisis_response()
        if self is AbuseiamClientId.GJOBS:
            return gjobs()
        if self is AbuseiamClientId.HAZMAT:
            return hazmat()
        if self is AbuseiamClientId.SAFE_BROWSING:
            return safe_browsing()
        if self is AbuseiamClientId.CLOUD:
            return cloud()
        if self is AbuseiamClientId.PANTHEON:
            return pantheon()
        if self is AbuseiamClientId.CLUSTER:
            return cluster()
        if self is AbuseiamClientId.KEEP:
            return keep()
        if self is AbuseiamClientId.APP_HISTORY:
            return app_history()
        if self is AbuseiamClientId.COMMERCIAL_ENTITY:
            return commercial_entity()
        if self is AbuseiamClientId.ARES_DATA_PROVIDER:
            return ares_data_provider()
        if self is AbuseiamClientId.ARES_DATA_WRITER:
            return ares_data_writer()
        if self is AbuseiamClientId.BIZBUILDER:
            return bizbuilder()
        if self is AbuseiamClientId.RITZ:
            return ritz()
        if self is AbuseiamClientId.POLLS:
            return polls()
        if self is AbuseiamClientId.APPINVITE:
            return appinvite()
