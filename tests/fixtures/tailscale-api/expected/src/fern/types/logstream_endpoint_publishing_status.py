

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LogstreamEndpointPublishingStatus(UniversalBaseModel):
    """
    Latest status of log stream publishing for a specific type of log.
    """

    last_activity: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="lastActivity"),
        pydantic.Field(
            alias="lastActivity", description="Timestamp of the most recent publishing activity, in RFC 3339 format."
        ),
    ]
    """
    Timestamp of the most recent publishing activity, in RFC 3339 format.
    """

    last_error: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="lastError"),
        pydantic.Field(alias="lastError", description="The most recent error (if any)."),
    ]
    """
    The most recent error (if any).
    """

    max_body_size: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="maxBodySize"),
        pydantic.Field(alias="maxBodySize", description="The size of the largest single request body."),
    ]
    """
    The size of the largest single request body.
    """

    num_bytes_sent: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="numBytesSent"),
        pydantic.Field(alias="numBytesSent", description="Total bytes published across all requests."),
    ]
    """
    Total bytes published across all requests.
    """

    num_entries_sent: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="numEntriesSent"),
        pydantic.Field(alias="numEntriesSent", description="The total number of entries published."),
    ]
    """
    The total number of entries published.
    """

    num_spoofed_entries: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="numSpoofedEntries"),
        pydantic.Field(
            alias="numSpoofedEntries",
            description="The number of spoofed entries published. A spoofed entry is one that failed to validate because we did not see receive a matching flow log from the other side of the connection.",
        ),
    ]
    """
    The number of spoofed entries published. A spoofed entry is one that failed to validate because we did not see receive a matching flow log from the other side of the connection.
    """

    num_total_requests: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="numTotalRequests"),
        pydantic.Field(
            alias="numTotalRequests", description="The total number of requests made to the streaming endpoint."
        ),
    ]
    """
    The total number of requests made to the streaming endpoint.
    """

    num_failed_requests: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="numFailedRequests"),
        pydantic.Field(
            alias="numFailedRequests",
            description="The total number of requests to the streaming endpoint that have failed.",
        ),
    ]
    """
    The total number of requests to the streaming endpoint that have failed.
    """

    rate_bytes_sent: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="rateBytesSent"),
        pydantic.Field(
            alias="rateBytesSent",
            description="The exponentially weighted moving average rate at which data is being streamed to the endpoint, in bytes per second.",
        ),
    ]
    """
    The exponentially weighted moving average rate at which data is being streamed to the endpoint, in bytes per second.
    """

    rate_entries_sent: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="rateEntriesSent"),
        pydantic.Field(
            alias="rateEntriesSent",
            description="The exponentially weighted moving average rate at which entries are being sent to the endpoint, in entries per second.",
        ),
    ]
    """
    The exponentially weighted moving average rate at which entries are being sent to the endpoint, in entries per second.
    """

    rate_total_requests: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="rateTotalRequests"),
        pydantic.Field(
            alias="rateTotalRequests",
            description="The exponentially weighted moving average rate at which requests are being made to the endpoint, in requests per second.",
        ),
    ]
    """
    The exponentially weighted moving average rate at which requests are being made to the endpoint, in requests per second.
    """

    rate_failed_requests: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="rateFailedRequests"),
        pydantic.Field(
            alias="rateFailedRequests",
            description="The exponentially weighted moving average rate at which requests are failing, in requests per second.",
        ),
    ]
    """
    The exponentially weighted moving average rate at which requests are failing, in requests per second.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
