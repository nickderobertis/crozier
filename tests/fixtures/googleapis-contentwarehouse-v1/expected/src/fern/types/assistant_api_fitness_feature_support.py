

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_fitness_feature_support_supported_activities_item import (
    AssistantApiFitnessFeatureSupportSupportedActivitiesItem,
)


class AssistantApiFitnessFeatureSupport(UniversalBaseModel):
    supported_activities: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiFitnessFeatureSupportSupportedActivitiesItem]],
        FieldMetadata(alias="supportedActivities"),
        pydantic.Field(
            alias="supportedActivities", description="A list of fitness activity types supported by this client."
        ),
    ] = None
    """
    A list of fitness activity types supported by this client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
