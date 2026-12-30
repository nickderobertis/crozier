

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_laa_feature import AssistantGroundingRankerLaaFeature
from .assistant_grounding_ranker_laa_features_binding_set import AssistantGroundingRankerLaaFeaturesBindingSet
from .assistant_grounding_ranker_laa_features_communication_endpoint import (
    AssistantGroundingRankerLaaFeaturesCommunicationEndpoint,
)
from .assistant_grounding_ranker_laa_features_contact import AssistantGroundingRankerLaaFeaturesContact
from .assistant_grounding_ranker_laa_features_provider import AssistantGroundingRankerLaaFeaturesProvider


class AssistantGroundingRankerLaaFeatures(UniversalBaseModel):
    binding_set: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerLaaFeaturesBindingSet],
        FieldMetadata(alias="bindingSet"),
        pydantic.Field(alias="bindingSet"),
    ] = None
    communication_endpoint: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerLaaFeaturesCommunicationEndpoint],
        FieldMetadata(alias="communicationEndpoint"),
        pydantic.Field(alias="communicationEndpoint"),
    ] = None
    contact: typing.Optional[AssistantGroundingRankerLaaFeaturesContact] = None
    features: typing.Optional[typing.List[AssistantGroundingRankerLaaFeature]] = None
    provider: typing.Optional[AssistantGroundingRankerLaaFeaturesProvider] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
