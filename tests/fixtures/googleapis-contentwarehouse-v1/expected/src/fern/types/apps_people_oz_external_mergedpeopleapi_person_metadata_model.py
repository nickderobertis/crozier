

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel(enum.StrEnum):
    """
    The person model that is used to construct this person.
    """

    PERSON_MODEL_UNKNOWN = "PERSON_MODEL_UNKNOWN"
    PROFILE_CENTRIC = "PROFILE_CENTRIC"
    CONTACT_CENTRIC = "CONTACT_CENTRIC"

    def visit(
        self,
        person_model_unknown: typing.Callable[[], T_Result],
        profile_centric: typing.Callable[[], T_Result],
        contact_centric: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel.PERSON_MODEL_UNKNOWN:
            return person_model_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel.PROFILE_CENTRIC:
            return profile_centric()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataModel.CONTACT_CENTRIC:
            return contact_centric()
