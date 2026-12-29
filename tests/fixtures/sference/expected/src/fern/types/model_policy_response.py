

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_policy_department_item import ModelPolicyDepartmentItem


class ModelPolicyResponse(UniversalBaseModel):
    org_allowlist: typing.Optional[typing.List[str]] = None
    departments: typing.Optional[typing.List[ModelPolicyDepartmentItem]] = None
    effective_for_viewer: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
