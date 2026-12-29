

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsCommunicationPersonalContactDataLogMatchedNameType(enum.StrEnum):
    """
    The matched name type of a contact candidate.
    """

    UNSPECIFIED = "UNSPECIFIED"
    GIVEN_NAME = "GIVEN_NAME"
    FAMILY_NAME = "FAMILY_NAME"
    FULL_NAME = "FULL_NAME"
    NICKNAME = "NICKNAME"
    OTHER = "OTHER"
    INITIAL_WITH_FAMILY_NAME = "INITIAL_WITH_FAMILY_NAME"
    EMAIL_USERNAME = "EMAIL_USERNAME"
    VANITY_NICKNAME = "VANITY_NICKNAME"
    GIVEN_NAME_ALIAS = "GIVEN_NAME_ALIAS"
    FULL_NAME_ALIAS = "FULL_NAME_ALIAS"
    HOMOPHONE_GIVEN_NAME = "HOMOPHONE_GIVEN_NAME"
    HOMOPHONE_FAMILY_NAME = "HOMOPHONE_FAMILY_NAME"
    HOMOPHONE_FULL_NAME = "HOMOPHONE_FULL_NAME"
    HOMOPHONE_NICKNAME = "HOMOPHONE_NICKNAME"
    GIVEN_MIDDLE_NAME = "GIVEN_MIDDLE_NAME"
    GIVEN_NAME_WITH_FAMILY_NAME_INITIAL = "GIVEN_NAME_WITH_FAMILY_NAME_INITIAL"
    EMAIL_OF_FAMILY_MEMBER = "EMAIL_OF_FAMILY_MEMBER"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        given_name: typing.Callable[[], T_Result],
        family_name: typing.Callable[[], T_Result],
        full_name: typing.Callable[[], T_Result],
        nickname: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        initial_with_family_name: typing.Callable[[], T_Result],
        email_username: typing.Callable[[], T_Result],
        vanity_nickname: typing.Callable[[], T_Result],
        given_name_alias: typing.Callable[[], T_Result],
        full_name_alias: typing.Callable[[], T_Result],
        homophone_given_name: typing.Callable[[], T_Result],
        homophone_family_name: typing.Callable[[], T_Result],
        homophone_full_name: typing.Callable[[], T_Result],
        homophone_nickname: typing.Callable[[], T_Result],
        given_middle_name: typing.Callable[[], T_Result],
        given_name_with_family_name_initial: typing.Callable[[], T_Result],
        email_of_family_member: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.UNSPECIFIED:
            return unspecified()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.GIVEN_NAME:
            return given_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.FAMILY_NAME:
            return family_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.FULL_NAME:
            return full_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.NICKNAME:
            return nickname()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.OTHER:
            return other()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.INITIAL_WITH_FAMILY_NAME:
            return initial_with_family_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.EMAIL_USERNAME:
            return email_username()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.VANITY_NICKNAME:
            return vanity_nickname()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.GIVEN_NAME_ALIAS:
            return given_name_alias()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.FULL_NAME_ALIAS:
            return full_name_alias()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.HOMOPHONE_GIVEN_NAME:
            return homophone_given_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.HOMOPHONE_FAMILY_NAME:
            return homophone_family_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.HOMOPHONE_FULL_NAME:
            return homophone_full_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.HOMOPHONE_NICKNAME:
            return homophone_nickname()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.GIVEN_MIDDLE_NAME:
            return given_middle_name()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.GIVEN_NAME_WITH_FAMILY_NAME_INITIAL:
            return given_name_with_family_name_initial()
        if self is AssistantLogsCommunicationPersonalContactDataLogMatchedNameType.EMAIL_OF_FAMILY_MEMBER:
            return email_of_family_member()
