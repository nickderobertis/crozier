

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LiveServerSessionResumptionUpdate(UniversalBaseModel):
    """
    Update of the session resumption state.

    Only sent if `session_resumption` was set in the connection config.
    """

    new_handle: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="newHandle"),
        pydantic.Field(
            alias="newHandle",
            description="New handle that represents state that can be resumed. Empty if `resumable`=false.",
        ),
    ] = None
    """
    New handle that represents state that can be resumed. Empty if `resumable`=false.
    """

    resumable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if session can be resumed at this point. It might be not possible to resume session at some points. In that case we send update empty new_handle and resumable=false. Example of such case could be model executing function calls or just generating. Resuming session (using previous session token) in such state will result in some data loss.
    """

    last_consumed_client_message_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastConsumedClientMessageIndex"),
        pydantic.Field(
            alias="lastConsumedClientMessageIndex",
            description="Index of last message sent by client that is included in state represented by this SessionResumptionToken. Only sent when `SessionResumptionConfig.transparent` is set.\n\nPresence of this index allows users to transparently reconnect and avoid issue of losing some part of realtime audio input/video. If client wishes to temporarily disconnect (for example as result of receiving GoAway) they can do it without losing state by buffering messages sent since last `SessionResumptionTokenUpdate`. This field will enable them to limit buffering (avoid keeping all requests in RAM).\n\nNote: This should not be used for when resuming a session at some time later -- in those cases partial audio and video frames are likely not needed.",
        ),
    ] = None
    """
    Index of last message sent by client that is included in state represented by this SessionResumptionToken. Only sent when `SessionResumptionConfig.transparent` is set.
    
    Presence of this index allows users to transparently reconnect and avoid issue of losing some part of realtime audio input/video. If client wishes to temporarily disconnect (for example as result of receiving GoAway) they can do it without losing state by buffering messages sent since last `SessionResumptionTokenUpdate`. This field will enable them to limit buffering (avoid keeping all requests in RAM).
    
    Note: This should not be used for when resuming a session at some time later -- in those cases partial audio and video frames are likely not needed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
