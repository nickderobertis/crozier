

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessGlobalStatus(UniversalBaseModel):
    """
    Global instrument status.
    """

    time_stamp: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="timeStamp"),
        pydantic.Field(
            alias="timeStamp",
            description="Date and time of the occurence in ISO 8601 format, e.g. 2017-03-13T15:17:03.",
        ),
    ] = None
    """
    Date and time of the occurence in ISO 8601 format, e.g. 2017-03-13T15:17:03.
    """

    process_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="processTime"),
        pydantic.Field(alias="processTime", description="Seconds since process start. Only available if running=true."),
    ] = None
    """
    Seconds since process start. Only available if running=true.
    """

    run_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="runId"),
        pydantic.Field(alias="runId", description="Unique id of the current process. Only available if running=true."),
    ] = None
    """
    Unique id of the current process. Only available if running=true.
    """

    on_hold: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="onHold"),
        pydantic.Field(alias="onHold", description="Global ON HOLD status."),
    ] = None
    """
    Global ON HOLD status.
    """

    foam_active: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="foamActive"),
        pydantic.Field(alias="foamActive", description="foam is active."),
    ] = None
    """
    foam is active.
    """

    current_error: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="currentError"),
        pydantic.Field(alias="currentError", description="Current error code."),
    ] = None
    """
    Current error code.
    """

    running: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Global process ON/OFF status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
