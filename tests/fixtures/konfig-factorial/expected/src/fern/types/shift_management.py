

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shift_management_state import ShiftManagementState


class ShiftManagement(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    start_at: typing.Optional[str] = None
    end_at: typing.Optional[str] = None
    state: typing.Optional[ShiftManagementState] = None
    notes: typing.Optional[str] = None
    location_id: typing.Optional[int] = None
    work_area_id: typing.Optional[int] = None
    extra_hours: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
