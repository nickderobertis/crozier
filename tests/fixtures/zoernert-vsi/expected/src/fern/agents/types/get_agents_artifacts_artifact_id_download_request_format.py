

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAgentsArtifactsArtifactIdDownloadRequestFormat(enum.StrEnum):
    JSON = "json"
    PDF = "pdf"
    DOCX = "docx"
    CSV = "csv"
    HTML = "html"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
        docx: typing.Callable[[], T_Result],
        csv: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAgentsArtifactsArtifactIdDownloadRequestFormat.JSON:
            return json()
        if self is GetAgentsArtifactsArtifactIdDownloadRequestFormat.PDF:
            return pdf()
        if self is GetAgentsArtifactsArtifactIdDownloadRequestFormat.DOCX:
            return docx()
        if self is GetAgentsArtifactsArtifactIdDownloadRequestFormat.CSV:
            return csv()
        if self is GetAgentsArtifactsArtifactIdDownloadRequestFormat.HTML:
            return html()
