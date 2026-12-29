

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_input import EventInput


class CreateSessionRequest(UniversalBaseModel):
    session_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sessionId"),
        pydantic.Field(
            alias="sessionId",
            description="The ID of the session to create. If not provided, a random session ID will be generated.",
        ),
    ] = None
    """
    The ID of the session to create. If not provided, a random session ID will be generated.
    """

    state: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The initial state of the session.
    """

    events: typing.Optional[typing.List[EventInput]] = pydantic.Field(default=None)
    """
    A list of events to initialize the session with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
