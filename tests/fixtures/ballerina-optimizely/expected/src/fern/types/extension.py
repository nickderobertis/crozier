

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field import Field
from .implementation import Implementation


class Extension(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the extension is archived
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time when the extension was initially created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description for the extension
    """

    edit_url: str = pydantic.Field()
    """
    The URL to load when editing the extension
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the extension is enabled. A disabled extension won't appear in the editor and won't be built into the snippet
    """

    fields: typing.Optional[typing.List[Field]] = pydantic.Field(default=None)
    """
    Array of editable fields in the extension
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the extension
    """

    implementation: Implementation
    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time when the extension was modified
    """

    name: str = pydantic.Field()
    """
    Name of the extension
    """

    project_id: int = pydantic.Field()
    """
    The project the extension is in
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
