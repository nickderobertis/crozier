

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem(UniversalBaseModel):
    user_id: typing.Optional[int] = None
    role_id: typing.Optional[int] = None
    tag_name: typing.Optional[str] = None
    tag_color: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
