

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_device_targeting_features_properties_surface_type import (
    AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType,
)


class AssistantGroundingRankerDeviceTargetingFeaturesProperties(UniversalBaseModel):
    """
    The properties of the device. They are static and won't change. Next ID: 4
    """

    device_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelId"),
        pydantic.Field(
            alias="deviceModelId",
            description="The model ID of the device. This should be globally unique across manufacturers/OEMs.",
        ),
    ] = None
    """
    The model ID of the device. This should be globally unique across manufacturers/OEMs.
    """

    is_owned_by_speaker: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOwnedBySpeaker"),
        pydantic.Field(
            alias="isOwnedBySpeaker", description="Indicate whether the device is owned by the user who is speaking."
        ),
    ] = None
    """
    Indicate whether the device is owned by the user who is speaking.
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerDeviceTargetingFeaturesPropertiesSurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(alias="surfaceType", description="Assistant surface type (ontology)."),
    ] = None
    """
    Assistant surface type (ontology).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
