

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalTimeRestriction(UniversalBaseModel):
    """
    Represents a range of time during which CallFire will send a call or text to recipients. Timeframe uses the local timezone of recipient's number
    """

    begin_hour: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginHour"),
        pydantic.Field(alias="beginHour", description="An hour of restriction start"),
    ] = None
    """
    An hour of restriction start
    """

    begin_minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginMinute"),
        pydantic.Field(alias="beginMinute", description="The minutes to start a restriction"),
    ] = None
    """
    The minutes to start a restriction
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    A restriction enabled
    """

    end_hour: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endHour"),
        pydantic.Field(alias="endHour", description="An hour of restriction end"),
    ] = None
    """
    An hour of restriction end
    """

    end_minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endMinute"),
        pydantic.Field(alias="endMinute", description="The minutes of restriction end"),
    ] = None
    """
    The minutes of restriction end
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
