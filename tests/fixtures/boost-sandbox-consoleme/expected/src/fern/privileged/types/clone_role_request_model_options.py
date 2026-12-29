

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloneRoleRequestModelOptions(UniversalBaseModel):
    assume_role_policy: typing.Optional[bool] = None
    tags: typing.Optional[bool] = None
    copy_description: typing.Optional[bool] = None
    description: typing.Optional[str] = None
    inline_policies: typing.Optional[bool] = None
    managed_policies: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
