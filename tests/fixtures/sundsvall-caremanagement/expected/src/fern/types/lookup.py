

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Lookup(UniversalBaseModel):
    """
    Lookup model - metadata entry (category, status, type, role, contact reason)
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name (machine-friendly key) of the lookup
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name"),
    ] = None
    """
    Display name
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
