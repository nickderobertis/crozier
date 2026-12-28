

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class Person(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Person ID
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Person's real name
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the person was created in the database
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the person was last updated
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
