

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_final_call_result import CallFinalCallResult
from .call_record import CallRecord
from .call_state import CallState
from .contact import Contact
from .note import Note


class Call(UniversalBaseModel):
    """
    Represents a call action sent or received by CallFire platform
    """

    agent_call: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="agentCall"),
        pydantic.Field(alias="agentCall", description="An internal call to an agent"),
    ] = None
    """
    An internal call to an agent
    """

    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Map of user-defined string attributes associated with an action
    """

    batch_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="batchId"),
        pydantic.Field(alias="batchId", description="An id of contact batch associated with an action"),
    ] = None
    """
    An id of contact batch associated with an action
    """

    campaign_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="campaignId"),
        pydantic.Field(
            alias="campaignId",
            description="An id of broadcast associated with an action if call is sent as part of call broadcast",
        ),
    ] = None
    """
    An id of broadcast associated with an action if call is sent as part of call broadcast
    """

    contact: typing.Optional[Contact] = None
    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT 
    """

    final_call_result: typing_extensions.Annotated[
        typing.Optional[CallFinalCallResult],
        FieldMetadata(alias="finalCallResult"),
        pydantic.Field(
            alias="finalCallResult",
            description="Result of a call (LA, AM, BUSY, DNC, XFER, NO_ANS, XFER_LEG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED, SD, POSTPONED, ABANDONED, SKIPPED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)",
        ),
    ] = None
    """
    Result of a call (LA, AM, BUSY, DNC, XFER, NO_ANS, XFER_LEG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED, SD, POSTPONED, ABANDONED, SKIPPED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumber"),
        pydantic.Field(alias="fromNumber", description="A sender's phone number in E.164 (11-digit) format"),
    ] = None
    """
    A sender's phone number in E.164 (11-digit) format
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of  an action
    """

    inbound: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is action inbound
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Labels associated with action or broadcast for this action
    """

    modified: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was modified, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT 
    """

    notes: typing.Optional[typing.List[Note]] = pydantic.Field(default=None)
    """
    Notes of call added by an agent
    """

    records: typing.Optional[typing.List[CallRecord]] = pydantic.Field(default=None)
    """
    List of call records, each record contains call details like originate time, duration, cost, notes made by agents. A single contact may have a multiple phone numbers. In this case if given call was sent as a part of broadcast with configured retry logic then each call record will contain details about attempted phone number
    """

    state: typing.Optional[CallState] = pydantic.Field(default=None)
    """
    State of an action (READY, SELECTED, CALLBACK, DISABLED, FINISHED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toNumber"),
        pydantic.Field(alias="toNumber", description="A recipient's phone number in E.164 (11-digit) format"),
    ] = None
    """
    A recipient's phone number in E.164 (11-digit) format
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
