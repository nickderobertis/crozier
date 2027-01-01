

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MasterProfileSectionItemId(enum.StrEnum):
    BASICS = "basics"
    LINKS = "links"
    SUMMARY = "summary"
    EXPERIENCE = "experience"
    EDUCATION = "education"
    PROJECTS = "projects"
    SKILLS = "skills"
    CERTIFICATIONS = "certifications"
    AWARDS = "awards"
    PUBLICATIONS = "publications"
    LANGUAGES = "languages"
    INTERESTS = "interests"
    VOLUNTEER = "volunteer"
    REFERENCES = "references"
    ACHIEVEMENTS = "achievements"
    CUSTOM = "custom"

    def visit(
        self,
        basics: typing.Callable[[], T_Result],
        links: typing.Callable[[], T_Result],
        summary: typing.Callable[[], T_Result],
        experience: typing.Callable[[], T_Result],
        education: typing.Callable[[], T_Result],
        projects: typing.Callable[[], T_Result],
        skills: typing.Callable[[], T_Result],
        certifications: typing.Callable[[], T_Result],
        awards: typing.Callable[[], T_Result],
        publications: typing.Callable[[], T_Result],
        languages: typing.Callable[[], T_Result],
        interests: typing.Callable[[], T_Result],
        volunteer: typing.Callable[[], T_Result],
        references: typing.Callable[[], T_Result],
        achievements: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MasterProfileSectionItemId.BASICS:
            return basics()
        if self is MasterProfileSectionItemId.LINKS:
            return links()
        if self is MasterProfileSectionItemId.SUMMARY:
            return summary()
        if self is MasterProfileSectionItemId.EXPERIENCE:
            return experience()
        if self is MasterProfileSectionItemId.EDUCATION:
            return education()
        if self is MasterProfileSectionItemId.PROJECTS:
            return projects()
        if self is MasterProfileSectionItemId.SKILLS:
            return skills()
        if self is MasterProfileSectionItemId.CERTIFICATIONS:
            return certifications()
        if self is MasterProfileSectionItemId.AWARDS:
            return awards()
        if self is MasterProfileSectionItemId.PUBLICATIONS:
            return publications()
        if self is MasterProfileSectionItemId.LANGUAGES:
            return languages()
        if self is MasterProfileSectionItemId.INTERESTS:
            return interests()
        if self is MasterProfileSectionItemId.VOLUNTEER:
            return volunteer()
        if self is MasterProfileSectionItemId.REFERENCES:
            return references()
        if self is MasterProfileSectionItemId.ACHIEVEMENTS:
            return achievements()
        if self is MasterProfileSectionItemId.CUSTOM:
            return custom()
