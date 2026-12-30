

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_assistant_interaction_features import (
    AssistantGroundingRankerAssistantInteractionFeatures,
)


class AssistantGroundingRankerLaaFeaturesCommunicationEndpoint(UniversalBaseModel):
    assistant_interaction_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerAssistantInteractionFeatures],
        FieldMetadata(alias="assistantInteractionFeatures"),
        pydantic.Field(alias="assistantInteractionFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
