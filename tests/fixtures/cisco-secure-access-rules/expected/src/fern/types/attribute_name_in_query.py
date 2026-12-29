

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeNameInQuery(enum.StrEnum):
    """
    The name of the attribute for use in the applications usage query parameter.
    """

    UMBRELLA_DESTINATION_APPLICATION_IDS = "umbrella.destination.application_ids"

    def visit(self, umbrella_destination_application_ids: typing.Callable[[], T_Result]) -> T_Result:
        if self is AttributeNameInQuery.UMBRELLA_DESTINATION_APPLICATION_IDS:
            return umbrella_destination_application_ids()
