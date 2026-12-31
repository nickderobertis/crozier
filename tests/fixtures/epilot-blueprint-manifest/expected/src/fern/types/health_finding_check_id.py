

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthFindingCheckId(enum.StrEnum):
    LIVE_READABILITY = "live_readability"
    REFERENTIAL_INTEGRITY = "referential_integrity"
    INSTALL_COMPLETENESS = "install_completeness"
    SCHEMA_CONSISTENCY = "schema_consistency"
    MAPPING_INTEGRITY = "mapping_integrity"
    EXECUTION_READINESS = "execution_readiness"
    CATALOG_HYGIENE = "catalog_hygiene"
    SPEC_CONFORMANCE = "spec_conformance"

    def visit(
        self,
        live_readability: typing.Callable[[], T_Result],
        referential_integrity: typing.Callable[[], T_Result],
        install_completeness: typing.Callable[[], T_Result],
        schema_consistency: typing.Callable[[], T_Result],
        mapping_integrity: typing.Callable[[], T_Result],
        execution_readiness: typing.Callable[[], T_Result],
        catalog_hygiene: typing.Callable[[], T_Result],
        spec_conformance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthFindingCheckId.LIVE_READABILITY:
            return live_readability()
        if self is HealthFindingCheckId.REFERENTIAL_INTEGRITY:
            return referential_integrity()
        if self is HealthFindingCheckId.INSTALL_COMPLETENESS:
            return install_completeness()
        if self is HealthFindingCheckId.SCHEMA_CONSISTENCY:
            return schema_consistency()
        if self is HealthFindingCheckId.MAPPING_INTEGRITY:
            return mapping_integrity()
        if self is HealthFindingCheckId.EXECUTION_READINESS:
            return execution_readiness()
        if self is HealthFindingCheckId.CATALOG_HYGIENE:
            return catalog_hygiene()
        if self is HealthFindingCheckId.SPEC_CONFORMANCE:
            return spec_conformance()
