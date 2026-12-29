

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_by_member_item_role import UsageByMemberItemRole


class UsageByMemberItem(UniversalBaseModel):
    user_id: str
    email: str
    department_id: typing.Optional[str] = None
    department_name: typing.Optional[str] = None
    role: UsageByMemberItemRole
    is_active: bool
    requests: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None
    effective_monthly_limit_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
