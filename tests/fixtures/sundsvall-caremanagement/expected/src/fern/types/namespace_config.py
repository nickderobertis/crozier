

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NamespaceConfig(UniversalBaseModel):
    """
    NamespaceConfig model
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the namespace"),
    ] = None
    """
    Display name of the namespace
    """

    short_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortCode"),
        pydantic.Field(alias="shortCode", description="Short code for the namespace"),
    ] = None
    """
    Short code for the namespace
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
