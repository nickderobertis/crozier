

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1timer import GoogleAssistantEmbeddedV1Timer
from .google_assistant_embedded_v1timers_state_fetch_error import GoogleAssistantEmbeddedV1TimersStateFetchError


class GoogleAssistantEmbeddedV1Timers(UniversalBaseModel):
    """
    Contains information about on-device timers for devices that support timers.
    """

    state_fetch_error: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1TimersStateFetchError],
        FieldMetadata(alias="stateFetchError"),
        pydantic.Field(
            alias="stateFetchError",
            description="Indicates if an error occurred while fetching timer state. If this value is missing, it can be assumed that the state fetch was successful.",
        ),
    ] = None
    """
    Indicates if an error occurred while fetching timer state. If this value is missing, it can be assumed that the state fetch was successful.
    """

    timers: typing.Optional[typing.List[GoogleAssistantEmbeddedV1Timer]] = pydantic.Field(default=None)
    """
    Information about all on-device timers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
