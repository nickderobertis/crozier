

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_status_object import BatchStatusObject
from .cancel_response_cancel_status import CancelResponseCancelStatus
from .cancel_response_result import CancelResponseResult
from .cancel_response_status import CancelResponseStatus


class CancelResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)."),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC).
    """

    result: typing.Optional[CancelResponseResult] = pydantic.Field(default=None)
    """
    The result of the cancellation operation. Always "success".
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cancelled order ID.
    """

    order_events: typing_extensions.Annotated[
        typing.Optional[BatchStatusObject], FieldMetadata(alias="OrderEvents"), pydantic.Field(alias="OrderEvents")
    ] = None
    received_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="receivedTime"),
        pydantic.Field(alias="receivedTime", description="The date and time the order cancellation was received."),
    ] = None
    """
    The date and time the order cancellation was received.
    """

    status: typing.Optional[CancelResponseStatus] = pydantic.Field(default=None)
    """
    The status of the order cancellation.
    """

    cancel_status: typing_extensions.Annotated[
        typing.Optional[CancelResponseCancelStatus],
        FieldMetadata(alias="cancelStatus"),
        pydantic.Field(alias="cancelStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
