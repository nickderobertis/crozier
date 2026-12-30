

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_record_result import CallRecordResult
from .call_recording import CallRecording
from .note import Note
from .question_response import QuestionResponse


class CallRecord(UniversalBaseModel):
    """
    Represents a call sent to a contact's number
    """

    answer_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="answerTime"),
        pydantic.Field(
            alias="answerTime",
            description="Timestamp when call was answered, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    Timestamp when call was answered, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    billed_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="billedAmount"),
        pydantic.Field(alias="billedAmount", description="A cost of the call"),
    ] = None
    """
    A cost of the call
    """

    caller_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="callerName"), pydantic.Field(alias="callerName", description="~")
    ] = None
    """
    ~
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration of the call in seconds
    """

    finish_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="finishTime"),
        pydantic.Field(
            alias="finishTime",
            description="Timestamp when call was finished, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    Timestamp when call was finished, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a call record
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Labels associated with a call action
    """

    notes: typing.Optional[typing.List[Note]] = pydantic.Field(default=None)
    """
    Notes of call added by agent
    """

    originate_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originateTime"),
        pydantic.Field(
            alias="originateTime",
            description="A date and time (timestamp) when call was originated by CallFire platform and went to downstream provider, formatted in unix time milliseconds (read only). Example: 1473781817000 ",
        ),
    ] = None
    """
    A date and time (timestamp) when call was originated by CallFire platform and went to downstream provider, formatted in unix time milliseconds (read only). Example: 1473781817000 
    """

    question_responses: typing_extensions.Annotated[
        typing.Optional[typing.List[QuestionResponse]],
        FieldMetadata(alias="questionResponses"),
        pydantic.Field(alias="questionResponses", description="Notes of call added by an agent"),
    ] = None
    """
    Notes of call added by an agent
    """

    recordings: typing.Optional[typing.List[CallRecording]] = pydantic.Field(default=None)
    """
    A list of voice recordings of the call
    """

    result: typing.Optional[CallRecordResult] = pydantic.Field(default=None)
    """
    ~
    """

    switch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="switchId"), pydantic.Field(alias="switchId", description="~")
    ] = None
    """
    ~
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toNumber"),
        pydantic.Field(
            alias="toNumber",
            description="A phone number to which a call was addressed. Phone number in E.164 format (11-digit). Example: 12132000384",
        ),
    ] = None
    """
    A phone number to which a call was addressed. Phone number in E.164 format (11-digit). Example: 12132000384
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
