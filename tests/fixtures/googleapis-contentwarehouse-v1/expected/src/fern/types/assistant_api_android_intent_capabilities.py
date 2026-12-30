

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_android_intent_capabilities_android_intent_capability import (
    AssistantApiAndroidIntentCapabilitiesAndroidIntentCapability,
)


class AssistantApiAndroidIntentCapabilities(UniversalBaseModel):
    """
    Capabilities related to Android intent support. These capabilities can apply to any device on the Android platform. Provides the list of Android package names that support a given Android intent.
    """

    android_intent_capability: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiAndroidIntentCapabilitiesAndroidIntentCapability]],
        FieldMetadata(alias="androidIntentCapability"),
        pydantic.Field(alias="androidIntentCapability"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
