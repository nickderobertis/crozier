

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SectionType(enum.StrEnum):
    WORK = "work"
    PROJECTS = "projects"
    SKILLS = "skills"
    EDUCATION = "education"

    def visit(
        self,
        work: typing.Callable[[], T_Result],
        projects: typing.Callable[[], T_Result],
        skills: typing.Callable[[], T_Result],
        education: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SectionType.WORK:
            return work()
        if self is SectionType.PROJECTS:
            return projects()
        if self is SectionType.SKILLS:
            return skills()
        if self is SectionType.EDUCATION:
            return education()
