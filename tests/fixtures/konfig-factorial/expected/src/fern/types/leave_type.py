

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LeaveType(UniversalBaseModel):
    id: typing.Optional[int] = None
    accrues: typing.Optional[bool] = None
    active: typing.Optional[bool] = None
    approval_required: typing.Optional[bool] = None
    attachment: typing.Optional[bool] = None
    color: typing.Optional[str] = None
    identifier: typing.Optional[str] = None
    name: typing.Optional[str] = None
    visibility: typing.Optional[bool] = None
    workable: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
