

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CallBroadcastStats(UniversalBaseModel):
    """
    ~
    """

    answering_machine_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="answeringMachineCount"),
        pydantic.Field(alias="answeringMachineCount", description="~"),
    ] = None
    """
    ~
    """

    billed_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="billedAmount"),
        pydantic.Field(alias="billedAmount", description="~"),
    ] = None
    """
    ~
    """

    billed_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="billedDuration"),
        pydantic.Field(alias="billedDuration", description="~"),
    ] = None
    """
    ~
    """

    busy_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="busyCount"), pydantic.Field(alias="busyCount", description="~")
    ] = None
    """
    ~
    """

    calls_attempted: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsAttempted"),
        pydantic.Field(alias="callsAttempted", description="~"),
    ] = None
    """
    ~
    """

    calls_awaiting_redial: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsAwaitingRedial"),
        pydantic.Field(alias="callsAwaitingRedial", description="~"),
    ] = None
    """
    ~
    """

    calls_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsDuration"),
        pydantic.Field(alias="callsDuration", description="~"),
    ] = None
    """
    ~
    """

    calls_live_answer: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsLiveAnswer"),
        pydantic.Field(alias="callsLiveAnswer", description="~"),
    ] = None
    """
    ~
    """

    calls_placed: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="callsPlaced"), pydantic.Field(alias="callsPlaced", description="~")
    ] = None
    """
    ~
    """

    calls_remaining: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callsRemaining"),
        pydantic.Field(alias="callsRemaining", description="~"),
    ] = None
    """
    ~
    """

    dialed_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dialedCount"), pydantic.Field(alias="dialedCount", description="~")
    ] = None
    """
    ~
    """

    do_not_call_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="doNotCallCount"),
        pydantic.Field(alias="doNotCallCount", description="~"),
    ] = None
    """
    ~
    """

    error_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="errorCount"), pydantic.Field(alias="errorCount", description="~")
    ] = None
    """
    ~
    """

    live_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="liveCount"), pydantic.Field(alias="liveCount", description="~")
    ] = None
    """
    ~
    """

    misc_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="miscCount"), pydantic.Field(alias="miscCount", description="~")
    ] = None
    """
    ~
    """

    no_answer_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="noAnswerCount"),
        pydantic.Field(alias="noAnswerCount", description="~"),
    ] = None
    """
    ~
    """

    remaining_outbound_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="remainingOutboundCount"),
        pydantic.Field(alias="remainingOutboundCount", description="~"),
    ] = None
    """
    ~
    """

    response_rate_percent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="responseRatePercent"),
        pydantic.Field(alias="responseRatePercent", description="~"),
    ] = None
    """
    ~
    """

    total_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount", description="~")
    ] = None
    """
    ~
    """

    total_outbound_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalOutboundCount"),
        pydantic.Field(alias="totalOutboundCount", description="~"),
    ] = None
    """
    ~
    """

    transfer_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transferCount"),
        pydantic.Field(alias="transferCount", description="~"),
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
