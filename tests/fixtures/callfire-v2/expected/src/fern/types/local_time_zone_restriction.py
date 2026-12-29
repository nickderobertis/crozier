

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalTimeZoneRestriction(UniversalBaseModel):
    """
    ~
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="~"),
    ] = None
    """
    ~
    """

    stop_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="stopTime"), pydantic.Field(alias="stopTime", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
