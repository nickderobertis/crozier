

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .group_entity import GroupEntity


class Group(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the group is archived
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time when the Exclusion Group was initially created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description for an Exclusion Group
    """

    entities: typing.Optional[typing.List[GroupEntity]] = pydantic.Field(default=None)
    """
    Array of Group Entities in the Exclusion Group
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Exclusion Group
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Exclusion Group was modified
    """

    name: str = pydantic.Field()
    """
    Name of the Exclusion Group
    """

    project_id: int = pydantic.Field()
    """
    The Project the Exclusion Group is in
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
