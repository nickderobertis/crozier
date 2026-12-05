

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invite_request_projects_item_role import InviteRequestProjectsItemRole


class InviteRequestProjectsItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Project's public ID
    """

    role: InviteRequestProjectsItemRole = pydantic.Field()
    """
    Project membership role
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
