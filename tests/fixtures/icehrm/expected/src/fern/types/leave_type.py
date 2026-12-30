

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leave_type_apply_beyond_current import LeaveTypeApplyBeyondCurrent
from .leave_type_carried_forward import LeaveTypeCarriedForward
from .leave_type_employee_can_apply import LeaveTypeEmployeeCanApply
from .leave_type_leave_accrue import LeaveTypeLeaveAccrue
from .leave_type_supervisor_leave_assign import LeaveTypeSupervisorLeaveAssign


class LeaveType(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leave type name (e.g., Annual Leave, Sick Leave)
    """

    supervisor_leave_assign: typing.Optional[LeaveTypeSupervisorLeaveAssign] = pydantic.Field(default=None)
    """
    Whether supervisor can assign this leave type
    """

    employee_can_apply: typing.Optional[LeaveTypeEmployeeCanApply] = pydantic.Field(default=None)
    """
    Whether employee can apply for this leave type
    """

    apply_beyond_current: typing.Optional[LeaveTypeApplyBeyondCurrent] = pydantic.Field(default=None)
    """
    Allow applying beyond current entitlement
    """

    leave_accrue: typing.Optional[LeaveTypeLeaveAccrue] = pydantic.Field(default=None)
    """
    Whether leave accrues over time
    """

    carried_forward: typing.Optional[LeaveTypeCarriedForward] = pydantic.Field(default=None)
    """
    Whether unused leave can be carried forward
    """

    default_per_year: typing.Optional[float] = pydantic.Field(default=None)
    """
    Default leave days per year
    """

    leave_color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Color code for calendar display
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
