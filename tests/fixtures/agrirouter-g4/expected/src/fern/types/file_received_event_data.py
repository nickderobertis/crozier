

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payload_uri import PayloadUri


class FileReceivedEventData(UniversalBaseModel):
    """
    Data structure for FILE_RECEIVED events. This event shall arrive whenever a big file transfer
    has completed in its entirety, i.e when big payload was sent as several message chunks, this
    event would be sent last when the complete payload is received.

    To read payload from this event when using the `payload_uri` field to download
    the complete payload, it is not required to provide Authorization for this
    request, as the URI itself contains access to that specific payload.

    These URIs are time-limited and would expire after at most 15 minutes, so clients
    should download the payload before that happens.
    """

    payload_uri: typing.Optional[PayloadUri] = None
    payload: typing.Optional[str] = pydantic.Field(default=None)
    """
    The payload of the file, base64 encoded. 
    Only one of `payload` or `payload_uri` can be present.
    """

    filename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional name of the file that is attached to messages as metadata.
    """

    receiving_endpoint_id: str = pydantic.Field()
    """
    Internally-generated agrirouter ID of the receiving endpoint.
    """

    sending_endpoint_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The agrirouter endpoint ID of the endpoint that sent the file.
    May be absent if the sender could not be determined for this file.
    """

    sent_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The timestamp when the sending application started transmitting the file,
    as reported by sending application.
    
    It reflects the client-provided send time and
    may be absent if the sender did not supply a sent timestamp.
    """

    message_type: str = pydantic.Field()
    """
    The message type of the received payload.
    See available types here:
    https://docs.agrirouter.com/agrirouter-interface-documentation/latest/tmt/overview.html
    """

    size: int = pydantic.Field()
    """
    The size of file payload in bytes.
    """

    message_ids: typing.List[str] = pydantic.Field()
    """
    List of agrirouter message IDs of the messages that carried the file payload chunks.
    To confirm the file, all of these IDs must be confirmed via `POST /confirmations`,
    since a file may be a concatenation of chunks from the sender.
    """

    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tenant ID of the to which receiving endpoint belongs. This is useful for confirming messages back to agrirouter.
    """

    teamset_context_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The teamset context ID that was provided by sending application when sending the message, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
