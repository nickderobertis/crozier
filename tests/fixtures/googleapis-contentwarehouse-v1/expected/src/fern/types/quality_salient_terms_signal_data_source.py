

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySalientTermsSignalDataSource(enum.StrEnum):
    """
    source is the type of the signal of this SignalData.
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
        if self is QualitySalientTermsSignalDataSource.BODY:
            return body()
        if self is QualitySalientTermsSignalDataSource.ANCHORS:
            return anchors()
        if self is QualitySalientTermsSignalDataSource.CLICKS:
            return clicks()
        if self is QualitySalientTermsSignalDataSource.TITLE:
            return title()
        if self is QualitySalientTermsSignalDataSource.NAME:
            return name()
        if self is QualitySalientTermsSignalDataSource.DATE:
            return date()
        if self is QualitySalientTermsSignalDataSource.URL:
            return url()
        if self is QualitySalientTermsSignalDataSource.ENTITY_NAVBOOST:
            return entity_navboost()
        if self is QualitySalientTermsSignalDataSource.SYNTHETIC_BODY:
            return synthetic_body()
