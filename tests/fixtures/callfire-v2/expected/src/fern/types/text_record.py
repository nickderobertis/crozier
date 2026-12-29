

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .text_record_text_result import TextRecordTextResult


class TextRecord(UniversalBaseModel):
    """
    Represents a text message sent to a contact's number
    """

    billed_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="billedAmount"),
        pydantic.Field(alias="billedAmount", description="A cost of a sent text"),
    ] = None
    """
    A cost of a sent text
    """

    caller_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="callerName"), pydantic.Field(alias="callerName", description="~")
    ] = None
    """
    ~
    """

    finish_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="finishTime"),
        pydantic.Field(
            alias="finishTime",
            description="A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a text record
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Labels associated with a text action
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text message
    """

    switch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="switchId"), pydantic.Field(alias="switchId", description="~")
    ] = None
    """
    ~
    """

    text_result: typing_extensions.Annotated[
        typing.Optional[TextRecordTextResult],
        FieldMetadata(alias="textResult"),
        pydantic.Field(
            alias="textResult",
            description="Result of a text (SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)",
        ),
    ] = None
    """
    Result of a text (SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toNumber"),
        pydantic.Field(alias="toNumber", description="An attempted phone number"),
    ] = None
    """
    An attempted phone number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
