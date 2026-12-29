

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreditUsage(UniversalBaseModel):
    """
    Contains statistics of billing plan usage
    """

    calls_duration_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsDurationMinutes"),
        pydantic.Field(
            alias="callsDurationMinutes", description="Sum of calls duration rounded to nearest whole minute"
        ),
    ] = None
    """
    Sum of calls duration rounded to nearest whole minute
    """

    credits_used: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="creditsUsed"),
        pydantic.Field(alias="creditsUsed", description="Total credits used calls and texts."),
    ] = None
    """
    Total credits used calls and texts.
    """

    interval_begin: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="intervalBegin"),
        pydantic.Field(
            alias="intervalBegin",
            description="Start of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    Start of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    interval_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="intervalEnd"),
        pydantic.Field(
            alias="intervalEnd",
            description="End of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    End of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    texts_sent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="textsSent"),
        pydantic.Field(alias="textsSent", description="Number of texts sent"),
    ] = None
    """
    Number of texts sent
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
