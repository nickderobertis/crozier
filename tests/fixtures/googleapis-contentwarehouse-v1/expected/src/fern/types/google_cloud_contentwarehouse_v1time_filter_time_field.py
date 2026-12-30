

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1TimeFilterTimeField(enum.StrEnum):
    """
    Specifies which time field to filter documents on. Defaults to TimeField.UPLOAD_TIME.
    """

    TIME_FIELD_UNSPECIFIED = "TIME_FIELD_UNSPECIFIED"
    CREATE_TIME = "CREATE_TIME"
    UPDATE_TIME = "UPDATE_TIME"
    DISPOSITION_TIME = "DISPOSITION_TIME"

    def visit(
        self,
        time_field_unspecified: typing.Callable[[], T_Result],
        create_time: typing.Callable[[], T_Result],
        update_time: typing.Callable[[], T_Result],
        disposition_time: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1TimeFilterTimeField.TIME_FIELD_UNSPECIFIED:
            return time_field_unspecified()
        if self is GoogleCloudContentwarehouseV1TimeFilterTimeField.CREATE_TIME:
            return create_time()
        if self is GoogleCloudContentwarehouseV1TimeFilterTimeField.UPDATE_TIME:
            return update_time()
        if self is GoogleCloudContentwarehouseV1TimeFilterTimeField.DISPOSITION_TIME:
            return disposition_time()
