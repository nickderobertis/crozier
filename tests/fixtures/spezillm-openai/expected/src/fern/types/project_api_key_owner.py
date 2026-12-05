

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_api_key_owner_type import ProjectApiKeyOwnerType
from .project_service_account import ProjectServiceAccount
from .project_user import ProjectUser


class ProjectApiKeyOwner(UniversalBaseModel):
    type: typing.Optional[ProjectApiKeyOwnerType] = pydantic.Field(default=None)
    """
    `user` or `service_account`
    """

    user: typing.Optional[ProjectUser] = None
    service_account: typing.Optional[ProjectServiceAccount] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
