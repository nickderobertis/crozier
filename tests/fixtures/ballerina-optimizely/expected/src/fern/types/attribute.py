

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attribute_condition_type import AttributeConditionType


class Attribute(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the Attribute has been archived
    """

    condition_type: typing.Optional[AttributeConditionType] = pydantic.Field(default=None)
    """
    Whether this Attribute is a custom dimension or custom attribute. If this is a custom dimension, it belongs to an Optimizely Classic experiment and is read-only.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of the Attribute
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Attribute
    """

    key: str = pydantic.Field()
    """
    Unique string identifier for this Attribute within the project
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Attribute was modified
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Attribute. For Full Stack projects, the name will be set to the value of the key.
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the project the Attribute belongs to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
