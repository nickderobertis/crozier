

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .throttling_policy_permission_info_type import ThrottlingPolicyPermissionInfoType


class ThrottlingPolicyPermissionInfo(UniversalBaseModel):
    type: typing.Optional[ThrottlingPolicyPermissionInfoType] = None
    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    roles for this permission
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
