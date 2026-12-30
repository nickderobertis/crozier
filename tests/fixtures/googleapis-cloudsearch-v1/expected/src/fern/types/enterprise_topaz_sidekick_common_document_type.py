

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCommonDocumentType(enum.StrEnum):
    """
    Type of the document.
    """

    UNKNOWN = "UNKNOWN"
    DOCUMENT = "DOCUMENT"
    PRESENTATION = "PRESENTATION"
    SPREADSHEET = "SPREADSHEET"
    PDF = "PDF"
    IMAGE = "IMAGE"
    BINARY_BLOB = "BINARY_BLOB"
    FUSION_TABLE = "FUSION_TABLE"
    FOLDER = "FOLDER"
    DRAWING = "DRAWING"
    VIDEO = "VIDEO"
    FORM = "FORM"
    LINK_URL = "LINK_URL"
    LINK_GO = "LINK_GO"
    LINK_GOO_GL = "LINK_GOO_GL"
    LINK_BIT_LY = "LINK_BIT_LY"
    LINK_GMAIL = "LINK_GMAIL"
    LINK_MAILTO = "LINK_MAILTO"
    VIDEO_YOUTUBE = "VIDEO_YOUTUBE"
    VIDEO_LIVE = "VIDEO_LIVE"
    GROUPS = "GROUPS"
    NEWS = "NEWS"
    SITES = "SITES"
    HANGOUT = "HANGOUT"
    AUDIO = "AUDIO"
    MS_WORD = "MS_WORD"
    MS_POWERPOINT = "MS_POWERPOINT"
    MS_EXCEL = "MS_EXCEL"
    MS_OUTLOOK = "MS_OUTLOOK"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
        presentation: typing.Callable[[], T_Result],
        spreadsheet: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        binary_blob: typing.Callable[[], T_Result],
        fusion_table: typing.Callable[[], T_Result],
        folder: typing.Callable[[], T_Result],
        drawing: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        form: typing.Callable[[], T_Result],
        link_url: typing.Callable[[], T_Result],
        link_go: typing.Callable[[], T_Result],
        link_goo_gl: typing.Callable[[], T_Result],
        link_bit_ly: typing.Callable[[], T_Result],
        link_gmail: typing.Callable[[], T_Result],
        link_mailto: typing.Callable[[], T_Result],
        video_youtube: typing.Callable[[], T_Result],
        video_live: typing.Callable[[], T_Result],
        groups: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        sites: typing.Callable[[], T_Result],
        hangout: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        ms_word: typing.Callable[[], T_Result],
        ms_powerpoint: typing.Callable[[], T_Result],
        ms_excel: typing.Callable[[], T_Result],
        ms_outlook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCommonDocumentType.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickCommonDocumentType.DOCUMENT:
            return document()
        if self is EnterpriseTopazSidekickCommonDocumentType.PRESENTATION:
            return presentation()
        if self is EnterpriseTopazSidekickCommonDocumentType.SPREADSHEET:
            return spreadsheet()
        if self is EnterpriseTopazSidekickCommonDocumentType.PDF:
            return pdf()
        if self is EnterpriseTopazSidekickCommonDocumentType.IMAGE:
            return image()
        if self is EnterpriseTopazSidekickCommonDocumentType.BINARY_BLOB:
            return binary_blob()
        if self is EnterpriseTopazSidekickCommonDocumentType.FUSION_TABLE:
            return fusion_table()
        if self is EnterpriseTopazSidekickCommonDocumentType.FOLDER:
            return folder()
        if self is EnterpriseTopazSidekickCommonDocumentType.DRAWING:
            return drawing()
        if self is EnterpriseTopazSidekickCommonDocumentType.VIDEO:
            return video()
        if self is EnterpriseTopazSidekickCommonDocumentType.FORM:
            return form()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_URL:
            return link_url()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_GO:
            return link_go()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_GOO_GL:
            return link_goo_gl()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_BIT_LY:
            return link_bit_ly()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_GMAIL:
            return link_gmail()
        if self is EnterpriseTopazSidekickCommonDocumentType.LINK_MAILTO:
            return link_mailto()
        if self is EnterpriseTopazSidekickCommonDocumentType.VIDEO_YOUTUBE:
            return video_youtube()
        if self is EnterpriseTopazSidekickCommonDocumentType.VIDEO_LIVE:
            return video_live()
        if self is EnterpriseTopazSidekickCommonDocumentType.GROUPS:
            return groups()
        if self is EnterpriseTopazSidekickCommonDocumentType.NEWS:
            return news()
        if self is EnterpriseTopazSidekickCommonDocumentType.SITES:
            return sites()
        if self is EnterpriseTopazSidekickCommonDocumentType.HANGOUT:
            return hangout()
        if self is EnterpriseTopazSidekickCommonDocumentType.AUDIO:
            return audio()
        if self is EnterpriseTopazSidekickCommonDocumentType.MS_WORD:
            return ms_word()
        if self is EnterpriseTopazSidekickCommonDocumentType.MS_POWERPOINT:
            return ms_powerpoint()
        if self is EnterpriseTopazSidekickCommonDocumentType.MS_EXCEL:
            return ms_excel()
        if self is EnterpriseTopazSidekickCommonDocumentType.MS_OUTLOOK:
            return ms_outlook()
