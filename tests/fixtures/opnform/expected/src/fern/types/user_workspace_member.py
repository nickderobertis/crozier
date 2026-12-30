

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserWorkspaceMember(UniversalBaseModel):
    id: typing.Optional[float] = None
    name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Role of the user inside the workspace (admin, member, viewer).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
