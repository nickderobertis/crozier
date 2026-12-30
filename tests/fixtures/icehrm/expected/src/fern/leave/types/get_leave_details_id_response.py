

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.employee_leave import EmployeeLeave
from ...types.leave_period import LeavePeriod
from ...types.leave_type import LeaveType
from .get_leave_details_id_response_days_item import GetLeaveDetailsIdResponseDaysItem


class GetLeaveDetailsIdResponse(UniversalBaseModel):
    status: typing.Optional[str] = None
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Leave request ID
    """

    current_balance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="currentBalance"),
        pydantic.Field(alias="currentBalance", description="Current leave balance for this leave type"),
    ] = None
    """
    Current leave balance for this leave type
    """

    leave: typing.Optional[EmployeeLeave] = None
    leave_type: typing_extensions.Annotated[
        typing.Optional[LeaveType], FieldMetadata(alias="leaveType"), pydantic.Field(alias="leaveType")
    ] = None
    leave_period: typing_extensions.Annotated[
        typing.Optional[LeavePeriod], FieldMetadata(alias="leavePeriod"), pydantic.Field(alias="leavePeriod")
    ] = None
    days: typing.Optional[typing.List[GetLeaveDetailsIdResponseDaysItem]] = pydantic.Field(default=None)
    """
    Individual leave days breakdown
    """

    logs: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    Leave request activity logs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
