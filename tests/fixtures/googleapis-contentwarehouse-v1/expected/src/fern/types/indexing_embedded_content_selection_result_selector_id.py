

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentSelectionResultSelectorId(enum.StrEnum):
    """
    Indicate which selector has made the decision.
    """

    NO_SELECTOR = "NO_SELECTOR"
    INELIGIBLE = "INELIGIBLE"
    NO_INDEX = "NO_INDEX"
    IMPORTANCE = "IMPORTANCE"
    HOME_PAGE = "HOME_PAGE"
    LIGHT_WEIGHT = "LIGHT_WEIGHT"
    SMARTPHONE = "SMARTPHONE"
    VIDEO_SIGNAL = "VIDEO_SIGNAL"
    VIDEO_CLASSIFER = "VIDEO_CLASSIFER"
    PINPOINT_SIGNAL = "PINPOINT_SIGNAL"
    CENTER_PIECE_SIGNAL = "CENTER_PIECE_SIGNAL"
    INDEXABLE_FRAGMENT = "INDEXABLE_FRAGMENT"
    ESCAPED_FRAGMENT = "ESCAPED_FRAGMENT"
    FRAGMENT_REDIRECT = "FRAGMENT_REDIRECT"
    META_REFRESH_REDIRECT = "META_REFRESH_REDIRECT"
    FORCE = "FORCE"
    FORCE_BY_TIMESTAMP = "FORCE_BY_TIMESTAMP"
    INTEREST = "INTEREST"
    IMPORTANCE_PROTECTED = "IMPORTANCE_PROTECTED"
    NOT_SUPPORTED_CRAWLER_ID = "NOT_SUPPORTED_CRAWLER_ID"
    BLACK_LIST = "BLACK_LIST"
    NEWS_ONLY = "NEWS_ONLY"
    SAMPLER = "SAMPLER"
    CONTENT_REPLACEMENT_WHITELIST = "CONTENT_REPLACEMENT_WHITELIST"
    SMART = "SMART"
    SMART_RANDOM = "SMART_RANDOM"
    SMARTPHONE_SMART = "SMARTPHONE_SMART"
    SMARTPHONE_REJECT = "SMARTPHONE_REJECT"
    SMART_GROUND_TRUTH = "SMART_GROUND_TRUTH"
    APP = "APP"
    CONTROL_GROUP = "CONTROL_GROUP"
    NAVBOOST_COUNT = "NAVBOOST_COUNT"
    DEFAULT_LIGHT = "DEFAULT_LIGHT"
    NEWS = "NEWS"

    def visit(
        self,
        no_selector: typing.Callable[[], T_Result],
        ineligible: typing.Callable[[], T_Result],
        no_index: typing.Callable[[], T_Result],
        importance: typing.Callable[[], T_Result],
        home_page: typing.Callable[[], T_Result],
        light_weight: typing.Callable[[], T_Result],
        smartphone: typing.Callable[[], T_Result],
        video_signal: typing.Callable[[], T_Result],
        video_classifer: typing.Callable[[], T_Result],
        pinpoint_signal: typing.Callable[[], T_Result],
        center_piece_signal: typing.Callable[[], T_Result],
        indexable_fragment: typing.Callable[[], T_Result],
        escaped_fragment: typing.Callable[[], T_Result],
        fragment_redirect: typing.Callable[[], T_Result],
        meta_refresh_redirect: typing.Callable[[], T_Result],
        force: typing.Callable[[], T_Result],
        force_by_timestamp: typing.Callable[[], T_Result],
        interest: typing.Callable[[], T_Result],
        importance_protected: typing.Callable[[], T_Result],
        not_supported_crawler_id: typing.Callable[[], T_Result],
        black_list: typing.Callable[[], T_Result],
        news_only: typing.Callable[[], T_Result],
        sampler: typing.Callable[[], T_Result],
        content_replacement_whitelist: typing.Callable[[], T_Result],
        smart: typing.Callable[[], T_Result],
        smart_random: typing.Callable[[], T_Result],
        smartphone_smart: typing.Callable[[], T_Result],
        smartphone_reject: typing.Callable[[], T_Result],
        smart_ground_truth: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
        control_group: typing.Callable[[], T_Result],
        navboost_count: typing.Callable[[], T_Result],
        default_light: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NO_SELECTOR:
            return no_selector()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.INELIGIBLE:
            return ineligible()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NO_INDEX:
            return no_index()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.IMPORTANCE:
            return importance()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.HOME_PAGE:
            return home_page()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.LIGHT_WEIGHT:
            return light_weight()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMARTPHONE:
            return smartphone()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.VIDEO_SIGNAL:
            return video_signal()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.VIDEO_CLASSIFER:
            return video_classifer()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.PINPOINT_SIGNAL:
            return pinpoint_signal()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.CENTER_PIECE_SIGNAL:
            return center_piece_signal()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.INDEXABLE_FRAGMENT:
            return indexable_fragment()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.ESCAPED_FRAGMENT:
            return escaped_fragment()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.FRAGMENT_REDIRECT:
            return fragment_redirect()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.META_REFRESH_REDIRECT:
            return meta_refresh_redirect()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.FORCE:
            return force()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.FORCE_BY_TIMESTAMP:
            return force_by_timestamp()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.INTEREST:
            return interest()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.IMPORTANCE_PROTECTED:
            return importance_protected()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NOT_SUPPORTED_CRAWLER_ID:
            return not_supported_crawler_id()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.BLACK_LIST:
            return black_list()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NEWS_ONLY:
            return news_only()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SAMPLER:
            return sampler()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.CONTENT_REPLACEMENT_WHITELIST:
            return content_replacement_whitelist()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMART:
            return smart()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMART_RANDOM:
            return smart_random()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMARTPHONE_SMART:
            return smartphone_smart()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMARTPHONE_REJECT:
            return smartphone_reject()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.SMART_GROUND_TRUTH:
            return smart_ground_truth()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.APP:
            return app()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.CONTROL_GROUP:
            return control_group()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NAVBOOST_COUNT:
            return navboost_count()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.DEFAULT_LIGHT:
            return default_light()
        if self is IndexingEmbeddedContentSelectionResultSelectorId.NEWS:
            return news()
