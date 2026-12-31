

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetProjectsResponseItemMembersItem(UniversalBaseModel):
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Username of the project member
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Role of the member in the project
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
