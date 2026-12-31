

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthResourceTypeCoverageSpecializedChecksItem(enum.StrEnum):
    LIVE_READABILITY = "live_readability"
    REFERENTIAL_INTEGRITY = "referential_integrity"
    INSTALL_COMPLETENESS = "install_completeness"
    SCHEMA_CONSISTENCY = "schema_consistency"
    MAPPING_INTEGRITY = "mapping_integrity"
    EXECUTION_READINESS = "execution_readiness"
    SPEC_CONFORMANCE = "spec_conformance"

    def visit(
        self,
        live_readability: typing.Callable[[], T_Result],
        referential_integrity: typing.Callable[[], T_Result],
        install_completeness: typing.Callable[[], T_Result],
        schema_consistency: typing.Callable[[], T_Result],
        mapping_integrity: typing.Callable[[], T_Result],
        execution_readiness: typing.Callable[[], T_Result],
        spec_conformance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthResourceTypeCoverageSpecializedChecksItem.LIVE_READABILITY:
            return live_readability()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.REFERENTIAL_INTEGRITY:
            return referential_integrity()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.INSTALL_COMPLETENESS:
            return install_completeness()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.SCHEMA_CONSISTENCY:
            return schema_consistency()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.MAPPING_INTEGRITY:
            return mapping_integrity()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.EXECUTION_READINESS:
            return execution_readiness()
        if self is HealthResourceTypeCoverageSpecializedChecksItem.SPEC_CONFORMANCE:
            return spec_conformance()
