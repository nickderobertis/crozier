

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultViewPlugin(enum.StrEnum):
    STRUCTURE = "structure"
    CANDIDATE_COLLECTION = "candidate-collection"
    ENTITY_TABLE = "entity-table"
    EVIDENCE_BUNDLE = "evidence-bundle"
    ALIGNMENT = "alignment"
    TRAJECTORY = "trajectory"
    METRIC_SERIES = "metric-series"
    MATRIX = "matrix"
    SCALAR_SUMMARY = "scalar-summary"

    def visit(
        self,
        structure: typing.Callable[[], T_Result],
        candidate_collection: typing.Callable[[], T_Result],
        entity_table: typing.Callable[[], T_Result],
        evidence_bundle: typing.Callable[[], T_Result],
        alignment: typing.Callable[[], T_Result],
        trajectory: typing.Callable[[], T_Result],
        metric_series: typing.Callable[[], T_Result],
        matrix: typing.Callable[[], T_Result],
        scalar_summary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResultViewPlugin.STRUCTURE:
            return structure()
        if self is ResultViewPlugin.CANDIDATE_COLLECTION:
            return candidate_collection()
        if self is ResultViewPlugin.ENTITY_TABLE:
            return entity_table()
        if self is ResultViewPlugin.EVIDENCE_BUNDLE:
            return evidence_bundle()
        if self is ResultViewPlugin.ALIGNMENT:
            return alignment()
        if self is ResultViewPlugin.TRAJECTORY:
            return trajectory()
        if self is ResultViewPlugin.METRIC_SERIES:
            return metric_series()
        if self is ResultViewPlugin.MATRIX:
            return matrix()
        if self is ResultViewPlugin.SCALAR_SUMMARY:
            return scalar_summary()
