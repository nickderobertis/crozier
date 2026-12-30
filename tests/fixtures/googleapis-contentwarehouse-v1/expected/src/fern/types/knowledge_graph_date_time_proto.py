

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeGraphDateTimeProto(UniversalBaseModel):
    """
    /////////// DATE //////////
    """

    days: typing.Optional[int] = pydantic.Field(default=None)
    """
    A day of month, 1-31. If present, year and month must be present as well, and must form a valid date.
    """

    hours: typing.Optional[int] = pydantic.Field(default=None)
    """
    Hour of the day, 0-23
    """

    microseconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Microsecond, in the interval [0, 999999]. If present, seconds have to be present as well.
    """

    minutes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minute, 0-59. If present, hours have to be present as well.
    """

    months: typing.Optional[int] = pydantic.Field(default=None)
    """
    A month, 1-12. If present, year must be present as well.
    """

    seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Second, in the interval [0, 60], where 60 is an exceptional value reserved for leap seconds. If present, minutes have to be present as well.
    """

    tz_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tzOffset"),
        pydantic.Field(
            alias="tzOffset",
            description="Timezone offset in seconds (can be positive/negative). If present, hours have to be present as well If absent, we expect the time above to be in local time (a.k.a. civil time, go/httat#civil_time).",
        ),
    ] = None
    """
    Timezone offset in seconds (can be positive/negative). If present, hours have to be present as well If absent, we expect the time above to be in local time (a.k.a. civil time, go/httat#civil_time).
    """

    years: typing.Optional[int] = pydantic.Field(default=None)
    """
    A year.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
