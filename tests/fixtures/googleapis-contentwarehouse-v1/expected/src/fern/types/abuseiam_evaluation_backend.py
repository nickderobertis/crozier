

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamEvaluationBackend(enum.StrEnum):
    """
    Who creates this Evaluation. This field is required.
    """

    UNKNOWN = "UNKNOWN"
    ADMIN = "ADMIN"
    GRADS = "GRADS"
    OCELOT = "OCELOT"
    SPAMIAM = "SPAMIAM"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    MAWLER = "MAWLER"
    SNEAKY_JS = "SNEAKY_JS"
    DOWNLOADER = "DOWNLOADER"
    PORN_CLASSIFIER = "PORN_CLASSIFIER"
    GIBBERISH_DETECTOR = "GIBBERISH_DETECTOR"
    ANTIVIRUS = "ANTIVIRUS"
    GAUSS = "GAUSS"
    REALUSERS = "REALUSERS"
    USERRANK = "USERRANK"
    GRADS_AGGRESSIVE = "GRADS_AGGRESSIVE"
    BULK_ACTION = "BULK_ACTION"
    BADWORD = "BADWORD"
    GAIA = "GAIA"
    LINKS_COUNT = "LINKS_COUNT"
    RE_RULE = "RE_RULE"
    SLAM = "SLAM"
    AUTHORRANK = "AUTHORRANK"
    USERRANK_BADNESS = "USERRANK_BADNESS"
    GAUSS_EXPLICIT = "GAUSS_EXPLICIT"
    GAUSS_IMPLICIT = "GAUSS_IMPLICIT"
    RETRIEVE_MESSAGE = "RETRIEVE_MESSAGE"
    SPAM_REPORT = "SPAM_REPORT"
    SQUEAL = "SQUEAL"
    BLOGGER_LOGS = "BLOGGER_LOGS"
    TRUSTRANK_PHISHING = "TRUSTRANK_PHISHING"
    CATFOOD = "CATFOOD"
    IMAGE_PORN_CLASSIFIER = "IMAGE_PORN_CLASSIFIER"
    OCELOT_IMPORT = "OCELOT_IMPORT"
    FIFE_IMAGE_FETCHER = "FIFE_IMAGE_FETCHER"
    FAST_RISING_FEATURES = "FAST_RISING_FEATURES"
    BOTGUARD = "BOTGUARD"
    NAME_CHECKER = "NAME_CHECKER"
    CHEETAH = "CHEETAH"
    GALLIFREY = "GALLIFREY"
    OCELOT_DELETE = "OCELOT_DELETE"
    RULE = "RULE"
    FOCUS = "FOCUS"
    VIDEO_THUMBNAILER = "VIDEO_THUMBNAILER"
    PATTERNLIST = "PATTERNLIST"
    METADATA = "METADATA"
    METADATA_IMPORT = "METADATA_IMPORT"
    NAME_DETECTOR = "NAME_DETECTOR"
    SHINGLE_COMPUTER = "SHINGLE_COMPUTER"
    WIGGUM = "WIGGUM"
    BINARY_EXPLORATION = "BINARY_EXPLORATION"
    REVNET = "REVNET"
    FURS = "FURS"
    YOUTUBE_CLASSIFIER = "YOUTUBE_CLASSIFIER"
    IDV = "IDV"
    CLUSTERCAT = "CLUSTERCAT"
    CHEETAH_IMPORT = "CHEETAH_IMPORT"
    CHEETAH_READ = "CHEETAH_READ"
    BOTGUARD_DECODE = "BOTGUARD_DECODE"
    QUOTASERVER = "QUOTASERVER"
    YOUTUBE = "YOUTUBE"
    BLOGGER = "BLOGGER"
    SOCIAL_GRAPH = "SOCIAL_GRAPH"
    WEB_SIGNALS = "WEB_SIGNALS"
    TRAWLER = "TRAWLER"
    NOTIFICATIONS = "NOTIFICATIONS"
    CASES = "CASES"
    BADURLS = "BADURLS"
    LINK_IMPORT = "LINK_IMPORT"
    SHINGLE_DEDUPER = "SHINGLE_DEDUPER"
    DEV_CONSOLE = "DEV_CONSOLE"
    METADATA_QUERY = "METADATA_QUERY"
    PLUS_PAGE = "PLUS_PAGE"
    YOUTUBE_VIDEO_INFO = "YOUTUBE_VIDEO_INFO"
    GOOGLE_ADMIN = "GOOGLE_ADMIN"
    RESPAY = "RESPAY"
    COOKBOOK = "COOKBOOK"
    EASY_LEARN = "EASY_LEARN"
    QUALITY_SAMPLER = "QUALITY_SAMPLER"
    BLOBSTORE = "BLOBSTORE"
    OWNER = "OWNER"
    POLICY = "POLICY"
    EXTERNAL = "EXTERNAL"
    ABUSEIAM_FEEDBACK = "ABUSEIAM_FEEDBACK"
    BIGSTORE = "BIGSTORE"
    PHOTO_SERVICE = "PHOTO_SERVICE"
    GRADS_RELATED = "GRADS_RELATED"
    REAPER = "REAPER"
    GATEKEEPER = "GATEKEEPER"
    VIPER = "VIPER"
    MSISDN = "MSISDN"
    VIDEO_REVIEW = "VIDEO_REVIEW"
    CSAI_MATCH = "CSAI_MATCH"
    REDQUEEN = "REDQUEEN"
    STREAMER_INDEXER = "STREAMER_INDEXER"
    DREMEL = "DREMEL"
    VISUAL_SEARCH_SERVICE_PORN = "VISUAL_SEARCH_SERVICE_PORN"
    VISUAL_SEARCH_SERVICE_OCR = "VISUAL_SEARCH_SERVICE_OCR"
    IMPLICIT_SOCIAL_GRAPH = "IMPLICIT_SOCIAL_GRAPH"
    EASY_LEARN_BLEND = "EASY_LEARN_BLEND"
    USER_AURA = "USER_AURA"
    GOOPS = "GOOPS"
    ANDROID_CHECKIN = "ANDROID_CHECKIN"
    ARES_DATA_PROVIDER = "ARES_DATA_PROVIDER"
    DROIDGUARD_VERDICT = "DROIDGUARD_VERDICT"
    ARES_DATA_WRITER = "ARES_DATA_WRITER"
    ADAPTIVE_QUOTA = "ADAPTIVE_QUOTA"
    AIAPLX = "AIAPLX"
    INFAME = "INFAME"
    ARES = "ARES"
    VISUAL_SEARCH_SERVICE_ICA = "VISUAL_SEARCH_SERVICE_ICA"
    VISUAL_SEARCH_SERVICE_BUTTON_DETECTION = "VISUAL_SEARCH_SERVICE_BUTTON_DETECTION"
    VISUAL_SEARCH_SERVICE_LOGO_DETECTION = "VISUAL_SEARCH_SERVICE_LOGO_DETECTION"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        grads: typing.Callable[[], T_Result],
        ocelot: typing.Callable[[], T_Result],
        spamiam: typing.Callable[[], T_Result],
        manual_review: typing.Callable[[], T_Result],
        mawler: typing.Callable[[], T_Result],
        sneaky_js: typing.Callable[[], T_Result],
        downloader: typing.Callable[[], T_Result],
        porn_classifier: typing.Callable[[], T_Result],
        gibberish_detector: typing.Callable[[], T_Result],
        antivirus: typing.Callable[[], T_Result],
        gauss: typing.Callable[[], T_Result],
        realusers: typing.Callable[[], T_Result],
        userrank: typing.Callable[[], T_Result],
        grads_aggressive: typing.Callable[[], T_Result],
        bulk_action: typing.Callable[[], T_Result],
        badword: typing.Callable[[], T_Result],
        gaia: typing.Callable[[], T_Result],
        links_count: typing.Callable[[], T_Result],
        re_rule: typing.Callable[[], T_Result],
        slam: typing.Callable[[], T_Result],
        authorrank: typing.Callable[[], T_Result],
        userrank_badness: typing.Callable[[], T_Result],
        gauss_explicit: typing.Callable[[], T_Result],
        gauss_implicit: typing.Callable[[], T_Result],
        retrieve_message: typing.Callable[[], T_Result],
        spam_report: typing.Callable[[], T_Result],
        squeal: typing.Callable[[], T_Result],
        blogger_logs: typing.Callable[[], T_Result],
        trustrank_phishing: typing.Callable[[], T_Result],
        catfood: typing.Callable[[], T_Result],
        image_porn_classifier: typing.Callable[[], T_Result],
        ocelot_import: typing.Callable[[], T_Result],
        fife_image_fetcher: typing.Callable[[], T_Result],
        fast_rising_features: typing.Callable[[], T_Result],
        botguard: typing.Callable[[], T_Result],
        name_checker: typing.Callable[[], T_Result],
        cheetah: typing.Callable[[], T_Result],
        gallifrey: typing.Callable[[], T_Result],
        ocelot_delete: typing.Callable[[], T_Result],
        rule: typing.Callable[[], T_Result],
        focus: typing.Callable[[], T_Result],
        video_thumbnailer: typing.Callable[[], T_Result],
        patternlist: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
        metadata_import: typing.Callable[[], T_Result],
        name_detector: typing.Callable[[], T_Result],
        shingle_computer: typing.Callable[[], T_Result],
        wiggum: typing.Callable[[], T_Result],
        binary_exploration: typing.Callable[[], T_Result],
        revnet: typing.Callable[[], T_Result],
        furs: typing.Callable[[], T_Result],
        youtube_classifier: typing.Callable[[], T_Result],
        idv: typing.Callable[[], T_Result],
        clustercat: typing.Callable[[], T_Result],
        cheetah_import: typing.Callable[[], T_Result],
        cheetah_read: typing.Callable[[], T_Result],
        botguard_decode: typing.Callable[[], T_Result],
        quotaserver: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        blogger: typing.Callable[[], T_Result],
        social_graph: typing.Callable[[], T_Result],
        web_signals: typing.Callable[[], T_Result],
        trawler: typing.Callable[[], T_Result],
        notifications: typing.Callable[[], T_Result],
        cases: typing.Callable[[], T_Result],
        badurls: typing.Callable[[], T_Result],
        link_import: typing.Callable[[], T_Result],
        shingle_deduper: typing.Callable[[], T_Result],
        dev_console: typing.Callable[[], T_Result],
        metadata_query: typing.Callable[[], T_Result],
        plus_page: typing.Callable[[], T_Result],
        youtube_video_info: typing.Callable[[], T_Result],
        google_admin: typing.Callable[[], T_Result],
        respay: typing.Callable[[], T_Result],
        cookbook: typing.Callable[[], T_Result],
        easy_learn: typing.Callable[[], T_Result],
        quality_sampler: typing.Callable[[], T_Result],
        blobstore: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
        policy: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
        abuseiam_feedback: typing.Callable[[], T_Result],
        bigstore: typing.Callable[[], T_Result],
        photo_service: typing.Callable[[], T_Result],
        grads_related: typing.Callable[[], T_Result],
        reaper: typing.Callable[[], T_Result],
        gatekeeper: typing.Callable[[], T_Result],
        viper: typing.Callable[[], T_Result],
        msisdn: typing.Callable[[], T_Result],
        video_review: typing.Callable[[], T_Result],
        csai_match: typing.Callable[[], T_Result],
        redqueen: typing.Callable[[], T_Result],
        streamer_indexer: typing.Callable[[], T_Result],
        dremel: typing.Callable[[], T_Result],
        visual_search_service_porn: typing.Callable[[], T_Result],
        visual_search_service_ocr: typing.Callable[[], T_Result],
        implicit_social_graph: typing.Callable[[], T_Result],
        easy_learn_blend: typing.Callable[[], T_Result],
        user_aura: typing.Callable[[], T_Result],
        goops: typing.Callable[[], T_Result],
        android_checkin: typing.Callable[[], T_Result],
        ares_data_provider: typing.Callable[[], T_Result],
        droidguard_verdict: typing.Callable[[], T_Result],
        ares_data_writer: typing.Callable[[], T_Result],
        adaptive_quota: typing.Callable[[], T_Result],
        aiaplx: typing.Callable[[], T_Result],
        infame: typing.Callable[[], T_Result],
        ares: typing.Callable[[], T_Result],
        visual_search_service_ica: typing.Callable[[], T_Result],
        visual_search_service_button_detection: typing.Callable[[], T_Result],
        visual_search_service_logo_detection: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamEvaluationBackend.UNKNOWN:
            return unknown()
        if self is AbuseiamEvaluationBackend.ADMIN:
            return admin()
        if self is AbuseiamEvaluationBackend.GRADS:
            return grads()
        if self is AbuseiamEvaluationBackend.OCELOT:
            return ocelot()
        if self is AbuseiamEvaluationBackend.SPAMIAM:
            return spamiam()
        if self is AbuseiamEvaluationBackend.MANUAL_REVIEW:
            return manual_review()
        if self is AbuseiamEvaluationBackend.MAWLER:
            return mawler()
        if self is AbuseiamEvaluationBackend.SNEAKY_JS:
            return sneaky_js()
        if self is AbuseiamEvaluationBackend.DOWNLOADER:
            return downloader()
        if self is AbuseiamEvaluationBackend.PORN_CLASSIFIER:
            return porn_classifier()
        if self is AbuseiamEvaluationBackend.GIBBERISH_DETECTOR:
            return gibberish_detector()
        if self is AbuseiamEvaluationBackend.ANTIVIRUS:
            return antivirus()
        if self is AbuseiamEvaluationBackend.GAUSS:
            return gauss()
        if self is AbuseiamEvaluationBackend.REALUSERS:
            return realusers()
        if self is AbuseiamEvaluationBackend.USERRANK:
            return userrank()
        if self is AbuseiamEvaluationBackend.GRADS_AGGRESSIVE:
            return grads_aggressive()
        if self is AbuseiamEvaluationBackend.BULK_ACTION:
            return bulk_action()
        if self is AbuseiamEvaluationBackend.BADWORD:
            return badword()
        if self is AbuseiamEvaluationBackend.GAIA:
            return gaia()
        if self is AbuseiamEvaluationBackend.LINKS_COUNT:
            return links_count()
        if self is AbuseiamEvaluationBackend.RE_RULE:
            return re_rule()
        if self is AbuseiamEvaluationBackend.SLAM:
            return slam()
        if self is AbuseiamEvaluationBackend.AUTHORRANK:
            return authorrank()
        if self is AbuseiamEvaluationBackend.USERRANK_BADNESS:
            return userrank_badness()
        if self is AbuseiamEvaluationBackend.GAUSS_EXPLICIT:
            return gauss_explicit()
        if self is AbuseiamEvaluationBackend.GAUSS_IMPLICIT:
            return gauss_implicit()
        if self is AbuseiamEvaluationBackend.RETRIEVE_MESSAGE:
            return retrieve_message()
        if self is AbuseiamEvaluationBackend.SPAM_REPORT:
            return spam_report()
        if self is AbuseiamEvaluationBackend.SQUEAL:
            return squeal()
        if self is AbuseiamEvaluationBackend.BLOGGER_LOGS:
            return blogger_logs()
        if self is AbuseiamEvaluationBackend.TRUSTRANK_PHISHING:
            return trustrank_phishing()
        if self is AbuseiamEvaluationBackend.CATFOOD:
            return catfood()
        if self is AbuseiamEvaluationBackend.IMAGE_PORN_CLASSIFIER:
            return image_porn_classifier()
        if self is AbuseiamEvaluationBackend.OCELOT_IMPORT:
            return ocelot_import()
        if self is AbuseiamEvaluationBackend.FIFE_IMAGE_FETCHER:
            return fife_image_fetcher()
        if self is AbuseiamEvaluationBackend.FAST_RISING_FEATURES:
            return fast_rising_features()
        if self is AbuseiamEvaluationBackend.BOTGUARD:
            return botguard()
        if self is AbuseiamEvaluationBackend.NAME_CHECKER:
            return name_checker()
        if self is AbuseiamEvaluationBackend.CHEETAH:
            return cheetah()
        if self is AbuseiamEvaluationBackend.GALLIFREY:
            return gallifrey()
        if self is AbuseiamEvaluationBackend.OCELOT_DELETE:
            return ocelot_delete()
        if self is AbuseiamEvaluationBackend.RULE:
            return rule()
        if self is AbuseiamEvaluationBackend.FOCUS:
            return focus()
        if self is AbuseiamEvaluationBackend.VIDEO_THUMBNAILER:
            return video_thumbnailer()
        if self is AbuseiamEvaluationBackend.PATTERNLIST:
            return patternlist()
        if self is AbuseiamEvaluationBackend.METADATA:
            return metadata()
        if self is AbuseiamEvaluationBackend.METADATA_IMPORT:
            return metadata_import()
        if self is AbuseiamEvaluationBackend.NAME_DETECTOR:
            return name_detector()
        if self is AbuseiamEvaluationBackend.SHINGLE_COMPUTER:
            return shingle_computer()
        if self is AbuseiamEvaluationBackend.WIGGUM:
            return wiggum()
        if self is AbuseiamEvaluationBackend.BINARY_EXPLORATION:
            return binary_exploration()
        if self is AbuseiamEvaluationBackend.REVNET:
            return revnet()
        if self is AbuseiamEvaluationBackend.FURS:
            return furs()
        if self is AbuseiamEvaluationBackend.YOUTUBE_CLASSIFIER:
            return youtube_classifier()
        if self is AbuseiamEvaluationBackend.IDV:
            return idv()
        if self is AbuseiamEvaluationBackend.CLUSTERCAT:
            return clustercat()
        if self is AbuseiamEvaluationBackend.CHEETAH_IMPORT:
            return cheetah_import()
        if self is AbuseiamEvaluationBackend.CHEETAH_READ:
            return cheetah_read()
        if self is AbuseiamEvaluationBackend.BOTGUARD_DECODE:
            return botguard_decode()
        if self is AbuseiamEvaluationBackend.QUOTASERVER:
            return quotaserver()
        if self is AbuseiamEvaluationBackend.YOUTUBE:
            return youtube()
        if self is AbuseiamEvaluationBackend.BLOGGER:
            return blogger()
        if self is AbuseiamEvaluationBackend.SOCIAL_GRAPH:
            return social_graph()
        if self is AbuseiamEvaluationBackend.WEB_SIGNALS:
            return web_signals()
        if self is AbuseiamEvaluationBackend.TRAWLER:
            return trawler()
        if self is AbuseiamEvaluationBackend.NOTIFICATIONS:
            return notifications()
        if self is AbuseiamEvaluationBackend.CASES:
            return cases()
        if self is AbuseiamEvaluationBackend.BADURLS:
            return badurls()
        if self is AbuseiamEvaluationBackend.LINK_IMPORT:
            return link_import()
        if self is AbuseiamEvaluationBackend.SHINGLE_DEDUPER:
            return shingle_deduper()
        if self is AbuseiamEvaluationBackend.DEV_CONSOLE:
            return dev_console()
        if self is AbuseiamEvaluationBackend.METADATA_QUERY:
            return metadata_query()
        if self is AbuseiamEvaluationBackend.PLUS_PAGE:
            return plus_page()
        if self is AbuseiamEvaluationBackend.YOUTUBE_VIDEO_INFO:
            return youtube_video_info()
        if self is AbuseiamEvaluationBackend.GOOGLE_ADMIN:
            return google_admin()
        if self is AbuseiamEvaluationBackend.RESPAY:
            return respay()
        if self is AbuseiamEvaluationBackend.COOKBOOK:
            return cookbook()
        if self is AbuseiamEvaluationBackend.EASY_LEARN:
            return easy_learn()
        if self is AbuseiamEvaluationBackend.QUALITY_SAMPLER:
            return quality_sampler()
        if self is AbuseiamEvaluationBackend.BLOBSTORE:
            return blobstore()
        if self is AbuseiamEvaluationBackend.OWNER:
            return owner()
        if self is AbuseiamEvaluationBackend.POLICY:
            return policy()
        if self is AbuseiamEvaluationBackend.EXTERNAL:
            return external()
        if self is AbuseiamEvaluationBackend.ABUSEIAM_FEEDBACK:
            return abuseiam_feedback()
        if self is AbuseiamEvaluationBackend.BIGSTORE:
            return bigstore()
        if self is AbuseiamEvaluationBackend.PHOTO_SERVICE:
            return photo_service()
        if self is AbuseiamEvaluationBackend.GRADS_RELATED:
            return grads_related()
        if self is AbuseiamEvaluationBackend.REAPER:
            return reaper()
        if self is AbuseiamEvaluationBackend.GATEKEEPER:
            return gatekeeper()
        if self is AbuseiamEvaluationBackend.VIPER:
            return viper()
        if self is AbuseiamEvaluationBackend.MSISDN:
            return msisdn()
        if self is AbuseiamEvaluationBackend.VIDEO_REVIEW:
            return video_review()
        if self is AbuseiamEvaluationBackend.CSAI_MATCH:
            return csai_match()
        if self is AbuseiamEvaluationBackend.REDQUEEN:
            return redqueen()
        if self is AbuseiamEvaluationBackend.STREAMER_INDEXER:
            return streamer_indexer()
        if self is AbuseiamEvaluationBackend.DREMEL:
            return dremel()
        if self is AbuseiamEvaluationBackend.VISUAL_SEARCH_SERVICE_PORN:
            return visual_search_service_porn()
        if self is AbuseiamEvaluationBackend.VISUAL_SEARCH_SERVICE_OCR:
            return visual_search_service_ocr()
        if self is AbuseiamEvaluationBackend.IMPLICIT_SOCIAL_GRAPH:
            return implicit_social_graph()
        if self is AbuseiamEvaluationBackend.EASY_LEARN_BLEND:
            return easy_learn_blend()
        if self is AbuseiamEvaluationBackend.USER_AURA:
            return user_aura()
        if self is AbuseiamEvaluationBackend.GOOPS:
            return goops()
        if self is AbuseiamEvaluationBackend.ANDROID_CHECKIN:
            return android_checkin()
        if self is AbuseiamEvaluationBackend.ARES_DATA_PROVIDER:
            return ares_data_provider()
        if self is AbuseiamEvaluationBackend.DROIDGUARD_VERDICT:
            return droidguard_verdict()
        if self is AbuseiamEvaluationBackend.ARES_DATA_WRITER:
            return ares_data_writer()
        if self is AbuseiamEvaluationBackend.ADAPTIVE_QUOTA:
            return adaptive_quota()
        if self is AbuseiamEvaluationBackend.AIAPLX:
            return aiaplx()
        if self is AbuseiamEvaluationBackend.INFAME:
            return infame()
        if self is AbuseiamEvaluationBackend.ARES:
            return ares()
        if self is AbuseiamEvaluationBackend.VISUAL_SEARCH_SERVICE_ICA:
            return visual_search_service_ica()
        if self is AbuseiamEvaluationBackend.VISUAL_SEARCH_SERVICE_BUTTON_DETECTION:
            return visual_search_service_button_detection()
        if self is AbuseiamEvaluationBackend.VISUAL_SEARCH_SERVICE_LOGO_DETECTION:
            return visual_search_service_logo_detection()
