

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType(enum.StrEnum):
    """
    Encodes if pkg_person was resolved via a name or relationship reference.
    """

    UNKNOWN_PKG_REFERENCE_TYPE = "UNKNOWN_PKG_REFERENCE_TYPE"
    PKG_NAME_REFERENCE = "PKG_NAME_REFERENCE"
    PKG_RELATIONSHIP_REFERENCE = "PKG_RELATIONSHIP_REFERENCE"

    def visit(
        self,
        unknown_pkg_reference_type: typing.Callable[[], T_Result],
        pkg_name_reference: typing.Callable[[], T_Result],
        pkg_relationship_reference: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType.UNKNOWN_PKG_REFERENCE_TYPE:
            return unknown_pkg_reference_type()
        if self is AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType.PKG_NAME_REFERENCE:
            return pkg_name_reference()
        if self is AssistantLogsCommunicationPersonalContactDataLogPkgReferenceType.PKG_RELATIONSHIP_REFERENCE:
            return pkg_relationship_reference()
