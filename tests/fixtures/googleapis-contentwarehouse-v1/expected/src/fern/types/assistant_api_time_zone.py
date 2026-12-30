

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiTimeZone(UniversalBaseModel):
    """
    A time zone. Conceptually, a time zone is a set of rules associated with a location that describes a UTC offset and how it changes over time (e.g. Daylight Saving Time). The offset is used to compute the local date and time.
    """

    iana_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ianaId"),
        pydantic.Field(
            alias="ianaId", description="Time zone in IANA format, e.g. America/Los_Angeles for USA Pacific Time."
        ),
    ] = None
    """
    Time zone in IANA format, e.g. America/Los_Angeles for USA Pacific Time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
