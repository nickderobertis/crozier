

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchDataDownloadFileFormatClass(enum.StrEnum):
    """
    Pragmatic classification of file formats - for filtering purposes
    """

    CLASS_UNDEFINED = "CLASS_UNDEFINED"
    CLASS_TABULAR = "CLASS_TABULAR"
    CLASS_DOCUMENT = "CLASS_DOCUMENT"
    CLASS_STRUCTURED = "CLASS_STRUCTURED"
    CLASS_IMAGE = "CLASS_IMAGE"
    CLASS_TEXT = "CLASS_TEXT"
    CLASS_ARCHIVE = "CLASS_ARCHIVE"
    CLASS_PRESENTATION = "CLASS_PRESENTATION"
    CLASS_VIDEO = "CLASS_VIDEO"
    CLASS_AUDIO = "CLASS_AUDIO"
    CLASS_GEOSPATIAL = "CLASS_GEOSPATIAL"
    CLASS_MEDICAL_IMAGING = "CLASS_MEDICAL_IMAGING"
    CLASS_COMPBIO = "CLASS_COMPBIO"
    CLASS_OTHER = "CLASS_OTHER"

    def visit(
        self,
        class_undefined: typing.Callable[[], T_Result],
        class_tabular: typing.Callable[[], T_Result],
        class_document: typing.Callable[[], T_Result],
        class_structured: typing.Callable[[], T_Result],
        class_image: typing.Callable[[], T_Result],
        class_text: typing.Callable[[], T_Result],
        class_archive: typing.Callable[[], T_Result],
        class_presentation: typing.Callable[[], T_Result],
        class_video: typing.Callable[[], T_Result],
        class_audio: typing.Callable[[], T_Result],
        class_geospatial: typing.Callable[[], T_Result],
        class_medical_imaging: typing.Callable[[], T_Result],
        class_compbio: typing.Callable[[], T_Result],
        class_other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_UNDEFINED:
            return class_undefined()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_TABULAR:
            return class_tabular()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_DOCUMENT:
            return class_document()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_STRUCTURED:
            return class_structured()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_IMAGE:
            return class_image()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_TEXT:
            return class_text()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_ARCHIVE:
            return class_archive()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_PRESENTATION:
            return class_presentation()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_VIDEO:
            return class_video()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_AUDIO:
            return class_audio()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_GEOSPATIAL:
            return class_geospatial()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_MEDICAL_IMAGING:
            return class_medical_imaging()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_COMPBIO:
            return class_compbio()
        if self is ResearchScienceSearchDataDownloadFileFormatClass.CLASS_OTHER:
            return class_other()
