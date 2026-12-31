

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetOrganizationMembersResponseMembersItem(UniversalBaseModel):
    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the member
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Role of the member in the organization
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
