

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsAppInfoSourceDataSource(enum.StrEnum):
    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    DEVICE_CONTENT = "DEVICE_CONTENT"
    FASTMAP = "FASTMAP"
    NAVBOOST = "NAVBOOST"
    MARMOT = "MARMOT"
    WHITELIST = "WHITELIST"
    PLAY_APPS_SEARCH = "PLAY_APPS_SEARCH"
    ASSISTANT_DEVICE_MODEL_CONTEXT = "ASSISTANT_DEVICE_MODEL_CONTEXT"
    DEVICE_ATTRIBUTE = "DEVICE_ATTRIBUTE"
    TELEPORT_SEARCH = "TELEPORT_SEARCH"
    FOREGROUND_SEARCH = "FOREGROUND_SEARCH"
    IMPLICIT_SEARCH = "IMPLICIT_SEARCH"
    MEDIA_PROVIDER = "MEDIA_PROVIDER"
    TELEPORT = "TELEPORT"
    AGGRESSIVE_IMPLICIT_SEARCH = "AGGRESSIVE_IMPLICIT_SEARCH"
    EMPTY_SEARCH = "EMPTY_SEARCH"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        device_content: typing.Callable[[], T_Result],
        fastmap: typing.Callable[[], T_Result],
        navboost: typing.Callable[[], T_Result],
        marmot: typing.Callable[[], T_Result],
        whitelist: typing.Callable[[], T_Result],
        play_apps_search: typing.Callable[[], T_Result],
        assistant_device_model_context: typing.Callable[[], T_Result],
        device_attribute: typing.Callable[[], T_Result],
        teleport_search: typing.Callable[[], T_Result],
        foreground_search: typing.Callable[[], T_Result],
        implicit_search: typing.Callable[[], T_Result],
        media_provider: typing.Callable[[], T_Result],
        teleport: typing.Callable[[], T_Result],
        aggressive_implicit_search: typing.Callable[[], T_Result],
        empty_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsAppInfoSourceDataSource.UNKNOWN_SOURCE:
            return unknown_source()
        if self is QualityActionsAppInfoSourceDataSource.DEVICE_CONTENT:
            return device_content()
        if self is QualityActionsAppInfoSourceDataSource.FASTMAP:
            return fastmap()
        if self is QualityActionsAppInfoSourceDataSource.NAVBOOST:
            return navboost()
        if self is QualityActionsAppInfoSourceDataSource.MARMOT:
            return marmot()
        if self is QualityActionsAppInfoSourceDataSource.WHITELIST:
            return whitelist()
        if self is QualityActionsAppInfoSourceDataSource.PLAY_APPS_SEARCH:
            return play_apps_search()
        if self is QualityActionsAppInfoSourceDataSource.ASSISTANT_DEVICE_MODEL_CONTEXT:
            return assistant_device_model_context()
        if self is QualityActionsAppInfoSourceDataSource.DEVICE_ATTRIBUTE:
            return device_attribute()
        if self is QualityActionsAppInfoSourceDataSource.TELEPORT_SEARCH:
            return teleport_search()
        if self is QualityActionsAppInfoSourceDataSource.FOREGROUND_SEARCH:
            return foreground_search()
        if self is QualityActionsAppInfoSourceDataSource.IMPLICIT_SEARCH:
            return implicit_search()
        if self is QualityActionsAppInfoSourceDataSource.MEDIA_PROVIDER:
            return media_provider()
        if self is QualityActionsAppInfoSourceDataSource.TELEPORT:
            return teleport()
        if self is QualityActionsAppInfoSourceDataSource.AGGRESSIVE_IMPLICIT_SEARCH:
            return aggressive_implicit_search()
        if self is QualityActionsAppInfoSourceDataSource.EMPTY_SEARCH:
            return empty_search()
