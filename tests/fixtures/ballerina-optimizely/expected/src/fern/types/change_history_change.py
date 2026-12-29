

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_detail import ChangeDetail
from .change_history_change_change_type import ChangeHistoryChangeChangeType
from .change_history_change_source import ChangeHistoryChangeSource
from .change_revision import ChangeRevision
from .entity import Entity
from .user import User


class ChangeHistoryChange(UniversalBaseModel):
    change_type: typing.Optional[ChangeHistoryChangeChangeType] = pydantic.Field(default=None)
    """
    Action performed on the entity.
    """

    changes: typing.Optional[typing.List[ChangeDetail]] = pydantic.Field(default=None)
    """
    List of change details.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created time of the current revision. Format is ISO 8601.
    """

    entity: typing.Optional[Entity] = None
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the change.
    """

    project_id: int = pydantic.Field()
    """
    ID of the project related to the entity.
    """

    revisions: typing.Optional[ChangeRevision] = None
    source: typing.Optional[ChangeHistoryChangeSource] = pydantic.Field(default=None)
    """
    Origin of the current revision.
    """

    summary: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human readable description of the change.
    """

    user: typing.Optional[User] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
