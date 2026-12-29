

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StoreType(enum.StrEnum):
    """
    Determines if an uploaded file should be marked as temporary or permanent.

    The parameter can have the following values:
    - `0` - do not mark an uploaded file as stored and remove it after 24 hours
    - `1` - mark the uploaded file as stored
    - `auto` - delegate the choice of the file-storing behavior to a project-wide setting called
      [auto-store](https://app.uploadcare.com/projects/-/settings/#storage).

    The default value depends on the user registration date.

    For all users registered after February 12, 2024 (UTC 13:30), the default value is `auto`.
    File-storing behavior depends entirely on what is set in the
    [storage settings](https://app.uploadcare.com/projects/-/settings/#storage) in the Dashboard.

    For users registered before February 12, 2024, the default value is `0`.
    To ensure that file storage in the project matches the settings in the Dashboard,
    change the value to `auto`.
    """

    ZERO = "0"
    ONE = "1"
    AUTO = "auto"

    def visit(
        self,
        zero: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StoreType.ZERO:
            return zero()
        if self is StoreType.ONE:
            return one()
        if self is StoreType.AUTO:
            return auto()
