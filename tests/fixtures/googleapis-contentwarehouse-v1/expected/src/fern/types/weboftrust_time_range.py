

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WeboftrustTimeRange(UniversalBaseModel):
    """
    Time range (start time and end time). Used to indicate the times in which a LiveResult is considered "hot" and thus a potential for boosting. Specified as Unix time (seconds since midnight, January 1, 1970). Time zone is same as that for query_start_time (i.e., GMT). Next ID: 3
    """

    end_unix_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endUnixTime"), pydantic.Field(alias="endUnixTime")
    ] = None
    start_unix_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startUnixTime"),
        pydantic.Field(
            alias="startUnixTime",
            description="Start and end times should always appear. Marked as optional to avoid breaking code.",
        ),
    ] = None
    """
    Start and end times should always appear. Marked as optional to avoid breaking code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
