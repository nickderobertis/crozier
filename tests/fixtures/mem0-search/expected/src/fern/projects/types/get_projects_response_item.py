

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_projects_response_item_members_item import GetProjectsResponseItemMembersItem


class GetProjectsResponseItem(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique numeric identifier of the project
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique string identifier of the project
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the project
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the project
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the project was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the project was last updated
    """

    members: typing.Optional[typing.List[GetProjectsResponseItemMembersItem]] = pydantic.Field(default=None)
    """
    List of members belonging to the project
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
