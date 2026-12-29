

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_gesture_capabilities import AssistantApiGestureCapabilities


class AssistantApiSelinaCapabilites(UniversalBaseModel):
    """
    The Soli capabilities on Elaine, including gestures and sleep sensing. go/dingo-dc-software Next ID: 4
    """

    gesture_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiGestureCapabilities],
        FieldMetadata(alias="gestureCapabilities"),
        pydantic.Field(alias="gestureCapabilities", description="A list of gestures that selina supports"),
    ] = None
    """
    A list of gestures that selina supports
    """

    selina_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="selinaSupported"),
        pydantic.Field(alias="selinaSupported", description="Whether the client supports selina."),
    ] = None
    """
    Whether the client supports selina.
    """

    sleep_sensing_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sleepSensingSupported"),
        pydantic.Field(
            alias="sleepSensingSupported",
            description="Whether the client can monitor sleep. This allows us to show sleep CUJ related information: go/TwilightDesign",
        ),
    ] = None
    """
    Whether the client can monitor sleep. This allows us to show sleep CUJ related information: go/TwilightDesign
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
