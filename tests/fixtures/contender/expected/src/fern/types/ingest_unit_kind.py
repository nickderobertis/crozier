

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IngestUnitKind(enum.StrEnum):
    """
    What a proposal would add to the master. `highlight` enriches an existing work entry with one
    new bullet (PR-E); the rest build a whole unit net-new (PR-B1), and a `basics-field` may instead
    be a `correction` of an already-set field (carried by `relationship`, PR-E). `certificate` is
    LEGACY: no new certificate proposals are built (DevPR31), but persisted pre-DevPR31 runs still
    carry them, and review/apply must keep honouring those.
    """

    BASICS_FIELD = "basics-field"
    WORK = "work"
    EDUCATION = "education"
    SKILL = "skill"
    CERTIFICATE = "certificate"
    PROFILE = "profile"
    LANGUAGE = "language"
    HIGHLIGHT = "highlight"

    def visit(
        self,
        basics_field: typing.Callable[[], T_Result],
        work: typing.Callable[[], T_Result],
        education: typing.Callable[[], T_Result],
        skill: typing.Callable[[], T_Result],
        certificate: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        language: typing.Callable[[], T_Result],
        highlight: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IngestUnitKind.BASICS_FIELD:
            return basics_field()
        if self is IngestUnitKind.WORK:
            return work()
        if self is IngestUnitKind.EDUCATION:
            return education()
        if self is IngestUnitKind.SKILL:
            return skill()
        if self is IngestUnitKind.CERTIFICATE:
            return certificate()
        if self is IngestUnitKind.PROFILE:
            return profile()
        if self is IngestUnitKind.LANGUAGE:
            return language()
        if self is IngestUnitKind.HIGHLIGHT:
            return highlight()
