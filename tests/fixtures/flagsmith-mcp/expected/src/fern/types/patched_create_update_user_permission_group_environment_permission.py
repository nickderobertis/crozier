

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedCreateUpdateUserPermissionGroupEnvironmentPermission(UniversalBaseModel):
    id: typing.Optional[int] = None
    permissions: typing.Optional[typing.List[str]] = None
    admin: typing.Optional[bool] = None
    group: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
