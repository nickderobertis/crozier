

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MasterProfileCustomSectionKind(enum.StrEnum):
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
        if self is MasterProfileCustomSectionKind.CERTIFICATIONS:
            return certifications()
        if self is MasterProfileCustomSectionKind.AWARDS:
            return awards()
        if self is MasterProfileCustomSectionKind.PUBLICATIONS:
            return publications()
        if self is MasterProfileCustomSectionKind.LANGUAGES:
            return languages()
        if self is MasterProfileCustomSectionKind.INTERESTS:
            return interests()
        if self is MasterProfileCustomSectionKind.VOLUNTEER:
            return volunteer()
        if self is MasterProfileCustomSectionKind.REFERENCES:
            return references()
        if self is MasterProfileCustomSectionKind.ACHIEVEMENTS:
            return achievements()
        if self is MasterProfileCustomSectionKind.CUSTOM:
            return custom()
