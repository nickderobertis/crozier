

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .datafile import Datafile


class Environment(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean representing whether the Environment is archived.
    """

    created: typing.Optional[str] = pydantic.Field(default=None)
    """
    Created time.
    """

    datafile: typing.Optional[Datafile] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of the Environment.
    """

    has_restricted_permissions: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean representing whether starting experiments should be restricted to publishers and above in this Environment.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of this Environment.
    """

    is_primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean representing if this is the primary (default) Environment.
    """

    key: str = pydantic.Field()
    """
    Unique string identifier for this Environment within the Project.
    """

    last_modified: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last modification time.
    """

    name: str = pydantic.Field()
    """
    Name of the Environment.
    """

    priority: typing.Optional[int] = pydantic.Field(default=None)
    """
    Integer representing the priority of the Environment. This is used for ordering in the UI.
    """

    project_id: int = pydantic.Field()
    """
    ID of the project of the Environment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
