

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine(enum.StrEnum):
    """
    The personal ingestion engine.
    """

    UNKNOWN_INGESTION_ENGINE = "UNKNOWN_INGESTION_ENGINE"
    PINTS = "PINTS"
    PACIFIC = "PACIFIC"

    def visit(
        self,
        unknown_ingestion_engine: typing.Callable[[], T_Result],
        pints: typing.Callable[[], T_Result],
        pacific: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine.UNKNOWN_INGESTION_ENGINE:
            return unknown_ingestion_engine()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine.PINTS:
            return pints()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPersonalDataIngestionEngine.PACIFIC:
            return pacific()
