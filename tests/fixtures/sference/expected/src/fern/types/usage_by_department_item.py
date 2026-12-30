

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsageByDepartmentItem(UniversalBaseModel):
    department_id: str
    name: str
    member_count: typing.Optional[int] = None
    requests: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None
    monthly_limit_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
