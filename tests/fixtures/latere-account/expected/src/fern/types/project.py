

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_actions_item import ProjectActionsItem
from .project_app import ProjectApp
from .project_owner import ProjectOwner


class Project(UniversalBaseModel):
    """
    A project: a place in a context that groups conversations and holds apps.
    """

    actions: typing.List[ProjectActionsItem] = pydantic.Field()
    """
    What the caller may do with the project now.
    """

    apps: typing.List[ProjectApp] = pydantic.Field()
    """
    The apps the project holds, in the order they were added.
    """

    created_at: dt.datetime
    created_by: str = pydantic.Field()
    """
    The person who created it, as `<issuer>|<subject>`.
    """

    id: str = pydantic.Field()
    """
    `prj_` and 26 characters.
    """

    instructions: str = pydantic.Field()
    """
    What every conversation started in the project reads; empty for none.
    """

    name: str
    owner: ProjectOwner = pydantic.Field()
    """
    The context the project belongs to, which never changes.
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    When the project was last changed or a conversation last started in it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
