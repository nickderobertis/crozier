

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .search_result_type import SearchResultType


class SearchResult(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the entity is archived.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time that the entity was created.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description for the entity if it has one.
    """

    experiment_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of experiment
    """

    feature_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The feature flag key
    """

    feature_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The feature flag name to display in the Optimizely app. Whitespaces and other non-alphanumeric characters allowed. Defaults to feature key if left empty.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the entity
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key of the entity.
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time that the entity was last modified.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the entity. This value will be the 'key' of the entity if there is no name.
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the project that contains the entity (if applicable)
    """

    project_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the project that contains the entity (if applicable)
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The current status for the entity if it has one.
    """

    type: typing.Optional[SearchResultType] = pydantic.Field(default=None)
    """
    Type of the entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
