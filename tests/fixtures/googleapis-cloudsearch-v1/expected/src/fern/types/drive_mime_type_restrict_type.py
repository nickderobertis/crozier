

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveMimeTypeRestrictType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    PDF = "PDF"
    DOCUMENT = "DOCUMENT"
    PRESENTATION = "PRESENTATION"
    SPREADSHEET = "SPREADSHEET"
    FORM = "FORM"
    DRAWING = "DRAWING"
    SCRIPT = "SCRIPT"
    MAP = "MAP"
    IMAGE = "IMAGE"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"
    FOLDER = "FOLDER"
    ARCHIVE = "ARCHIVE"
    SITE = "SITE"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
        presentation: typing.Callable[[], T_Result],
        spreadsheet: typing.Callable[[], T_Result],
        form: typing.Callable[[], T_Result],
        drawing: typing.Callable[[], T_Result],
        script: typing.Callable[[], T_Result],
        map_: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        folder: typing.Callable[[], T_Result],
        archive: typing.Callable[[], T_Result],
        site: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveMimeTypeRestrictType.UNSPECIFIED:
            return unspecified()
        if self is DriveMimeTypeRestrictType.PDF:
            return pdf()
        if self is DriveMimeTypeRestrictType.DOCUMENT:
            return document()
        if self is DriveMimeTypeRestrictType.PRESENTATION:
            return presentation()
        if self is DriveMimeTypeRestrictType.SPREADSHEET:
            return spreadsheet()
        if self is DriveMimeTypeRestrictType.FORM:
            return form()
        if self is DriveMimeTypeRestrictType.DRAWING:
            return drawing()
        if self is DriveMimeTypeRestrictType.SCRIPT:
            return script()
        if self is DriveMimeTypeRestrictType.MAP:
            return map_()
        if self is DriveMimeTypeRestrictType.IMAGE:
            return image()
        if self is DriveMimeTypeRestrictType.AUDIO:
            return audio()
        if self is DriveMimeTypeRestrictType.VIDEO:
            return video()
        if self is DriveMimeTypeRestrictType.FOLDER:
            return folder()
        if self is DriveMimeTypeRestrictType.ARCHIVE:
            return archive()
        if self is DriveMimeTypeRestrictType.SITE:
            return site()
