

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1DocumentRawDocumentFileType(enum.StrEnum):
    """
    This is used when DocAI was not used to load the document and parsing/ extracting is needed for the inline_raw_document. For example, if inline_raw_document is the byte representation of a PDF file, then this should be set to: RAW_DOCUMENT_FILE_TYPE_PDF.
    """

    RAW_DOCUMENT_FILE_TYPE_UNSPECIFIED = "RAW_DOCUMENT_FILE_TYPE_UNSPECIFIED"
    RAW_DOCUMENT_FILE_TYPE_PDF = "RAW_DOCUMENT_FILE_TYPE_PDF"
    RAW_DOCUMENT_FILE_TYPE_DOCX = "RAW_DOCUMENT_FILE_TYPE_DOCX"
    RAW_DOCUMENT_FILE_TYPE_XLSX = "RAW_DOCUMENT_FILE_TYPE_XLSX"
    RAW_DOCUMENT_FILE_TYPE_PPTX = "RAW_DOCUMENT_FILE_TYPE_PPTX"
    RAW_DOCUMENT_FILE_TYPE_TEXT = "RAW_DOCUMENT_FILE_TYPE_TEXT"
    RAW_DOCUMENT_FILE_TYPE_TIFF = "RAW_DOCUMENT_FILE_TYPE_TIFF"

    def visit(
        self,
        raw_document_file_type_unspecified: typing.Callable[[], T_Result],
        raw_document_file_type_pdf: typing.Callable[[], T_Result],
        raw_document_file_type_docx: typing.Callable[[], T_Result],
        raw_document_file_type_xlsx: typing.Callable[[], T_Result],
        raw_document_file_type_pptx: typing.Callable[[], T_Result],
        raw_document_file_type_text: typing.Callable[[], T_Result],
        raw_document_file_type_tiff: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_UNSPECIFIED:
            return raw_document_file_type_unspecified()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_PDF:
            return raw_document_file_type_pdf()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_DOCX:
            return raw_document_file_type_docx()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_XLSX:
            return raw_document_file_type_xlsx()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_PPTX:
            return raw_document_file_type_pptx()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_TEXT:
            return raw_document_file_type_text()
        if self is GoogleCloudContentwarehouseV1DocumentRawDocumentFileType.RAW_DOCUMENT_FILE_TYPE_TIFF:
            return raw_document_file_type_tiff()
