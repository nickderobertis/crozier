

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1fitness_activity import GoogleAssistantEmbeddedV1FitnessActivity


class GoogleAssistantEmbeddedV1FitnessActivities(UniversalBaseModel):
    """
    Contains information about on-device fitness activities for devices that support fitness.
    """

    fitness_activities: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleAssistantEmbeddedV1FitnessActivity]],
        FieldMetadata(alias="fitnessActivities"),
        pydantic.Field(alias="fitnessActivities", description="Information about all on-device activities."),
    ] = None
    """
    Information about all on-device activities.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
