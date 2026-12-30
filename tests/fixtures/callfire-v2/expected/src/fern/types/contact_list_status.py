

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContactListStatus(enum.StrEnum):
    """
    A current status of a contact list, available values: ACTIVE - contact list is ready, VALIDATING - contact list validation is in progress, IMPORTING - importing is in progress, IMPORT_FAILED - in case of errors occurred during the importing, ERRORS - contact list has validation errors, DELETED - contact list was deleted, PARSE_FAILED - contacts cannot be parsed, COLUMN_TOO_LARGE - if size of phone number or any other column exceeds 255 characters
    """

    ACTIVE = "ACTIVE"
    VALIDATING = "VALIDATING"
    IMPORTING = "IMPORTING"
    IMPORT_FAILED = "IMPORT_FAILED"
    ERRORS = "ERRORS"
    DELETED = "DELETED"
    PARSE_FAILED = "PARSE_FAILED"
    COLUMN_TOO_LARGE = "COLUMN_TOO_LARGE"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        validating: typing.Callable[[], T_Result],
        importing: typing.Callable[[], T_Result],
        import_failed: typing.Callable[[], T_Result],
        errors: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        parse_failed: typing.Callable[[], T_Result],
        column_too_large: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContactListStatus.ACTIVE:
            return active()
        if self is ContactListStatus.VALIDATING:
            return validating()
        if self is ContactListStatus.IMPORTING:
            return importing()
        if self is ContactListStatus.IMPORT_FAILED:
            return import_failed()
        if self is ContactListStatus.ERRORS:
            return errors()
        if self is ContactListStatus.DELETED:
            return deleted()
        if self is ContactListStatus.PARSE_FAILED:
            return parse_failed()
        if self is ContactListStatus.COLUMN_TOO_LARGE:
            return column_too_large()
