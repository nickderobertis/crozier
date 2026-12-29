

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySalientTermsSignalTermDataSource(enum.StrEnum):
    """
    source is the type of the signal of this SignalTermData.
    """

    BODY = "BODY"
    ANCHORS = "ANCHORS"
    CLICKS = "CLICKS"
    TITLE = "TITLE"
    NAME = "NAME"
    DATE = "DATE"
    URL = "URL"
    ENTITY_NAVBOOST = "ENTITY_NAVBOOST"
    SYNTHETIC_BODY = "SYNTHETIC_BODY"

    def visit(
        self,
        body: typing.Callable[[], T_Result],
        anchors: typing.Callable[[], T_Result],
        clicks: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        entity_navboost: typing.Callable[[], T_Result],
        synthetic_body: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualitySalientTermsSignalTermDataSource.BODY:
            return body()
        if self is QualitySalientTermsSignalTermDataSource.ANCHORS:
            return anchors()
        if self is QualitySalientTermsSignalTermDataSource.CLICKS:
            return clicks()
        if self is QualitySalientTermsSignalTermDataSource.TITLE:
            return title()
        if self is QualitySalientTermsSignalTermDataSource.NAME:
            return name()
        if self is QualitySalientTermsSignalTermDataSource.DATE:
            return date()
        if self is QualitySalientTermsSignalTermDataSource.URL:
            return url()
        if self is QualitySalientTermsSignalTermDataSource.ENTITY_NAVBOOST:
            return entity_navboost()
        if self is QualitySalientTermsSignalTermDataSource.SYNTHETIC_BODY:
            return synthetic_body()
