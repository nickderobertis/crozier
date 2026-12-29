

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_output import EventOutput


class Session(UniversalBaseModel):
    """
    Represents a series of interactions between a user and agents.
    """

    id: str = pydantic.Field()
    """
    Unique identifier of the session.
    """

    app_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appName"),
        pydantic.Field(alias="appName", description="Application name that owns the session."),
    ]
    """
    Application name that owns the session.
    """

    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="User ID that owns the session.")
    ]
    """
    User ID that owns the session.
    """

    state: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Current persisted session state.
    """

    events: typing.Optional[typing.List[EventOutput]] = pydantic.Field(default=None)
    """
    Ordered event history for the session, including user, model, and tool events (e.g. user input, model response, function call/response).
    """

    last_update_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastUpdateTime"),
        pydantic.Field(
            alias="lastUpdateTime", description="Unix timestamp in seconds for the most recent session update."
        ),
    ] = None
    """
    Unix timestamp in seconds for the most recent session update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
