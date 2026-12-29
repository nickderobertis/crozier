

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Entity(UniversalBaseModel):
    api_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated URL to access the entity by using the public API.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the entity.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the entity.
    """

    sub_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional field for entities that have sub_types (projects, experiments, extensions, pages, etc)
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the entity as defined by the public API.
    """

    ui_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated URL to access the entity using Optimizely UI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
