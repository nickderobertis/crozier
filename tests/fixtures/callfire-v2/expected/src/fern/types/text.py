

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact import Contact
from .media import Media
from .text_final_text_result import TextFinalTextResult
from .text_record import TextRecord
from .text_state import TextState


class Text(UniversalBaseModel):
    """
    Represents a text action sent or received by CallFire platform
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
            alias="campaignId", description="An id of broadcast if given text was sent as a part of text broadcast"
        ),
    ] = None
    """
    An id of broadcast if given text was sent as a part of text broadcast
    """

    contact: typing.Optional[Contact] = None
    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    final_text_result: typing_extensions.Annotated[
        typing.Optional[TextFinalTextResult],
        FieldMetadata(alias="finalTextResult"),
        pydantic.Field(
            alias="finalTextResult",
            description="Result of text (SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)",
        ),
    ] = None
    """
    Result of text (SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumber"),
        pydantic.Field(
            alias="fromNumber",
            description="Sender's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076",
        ),
    ] = None
    """
    Sender's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of an action
    """

    inbound: typing.Optional[bool] = pydantic.Field(default=None)
    """
    An action inbound
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Labels associated with an action
    """

    media: typing.Optional[typing.List[Media]] = pydantic.Field(default=None)
    """
    ~
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text message
    """

    modified: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was modified, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    records: typing.Optional[typing.List[TextRecord]] = pydantic.Field(default=None)
    """
    List of text records, each record contains additional details: time of sending, cost, current state.  A single contact may have multiple numbers. If given text was sent as part of broadcast with configured retry logic then each text record will contain details about attempted number
    """

    state: typing.Optional[TextState] = pydantic.Field(default=None)
    """
    Current state of an action (READY, SELECTED, CALLBACK, DISABLED, FINISHED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toNumber"),
        pydantic.Field(
            alias="toNumber",
            description="Recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076",
        ),
    ] = None
    """
    Recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
