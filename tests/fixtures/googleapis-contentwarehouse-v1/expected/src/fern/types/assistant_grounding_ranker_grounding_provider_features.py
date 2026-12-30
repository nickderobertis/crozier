

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_contact_grounding_provider_features import (
    AssistantGroundingRankerContactGroundingProviderFeatures,
)
from .assistant_grounding_ranker_device_grounding_provider_features import (
    AssistantGroundingRankerDeviceGroundingProviderFeatures,
)
from .assistant_grounding_ranker_endpoint_grounding_provider_features import (
    AssistantGroundingRankerEndpointGroundingProviderFeatures,
)
from .assistant_grounding_ranker_media_grounding_provider_features import (
    AssistantGroundingRankerMediaGroundingProviderFeatures,
)
from .assistant_grounding_ranker_podcast_grounding_provider_features import (
    AssistantGroundingRankerPodcastGroundingProviderFeatures,
)
from .assistant_grounding_ranker_provider_grounding_provider_features import (
    AssistantGroundingRankerProviderGroundingProviderFeatures,
)


class AssistantGroundingRankerGroundingProviderFeatures(UniversalBaseModel):
    """
    Next ID: 7
    """

    contact_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerContactGroundingProviderFeatures],
        FieldMetadata(alias="contactGroundingProviderFeatures"),
        pydantic.Field(alias="contactGroundingProviderFeatures"),
    ] = None
    device_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerDeviceGroundingProviderFeatures],
        FieldMetadata(alias="deviceGroundingProviderFeatures"),
        pydantic.Field(alias="deviceGroundingProviderFeatures"),
    ] = None
    endpoint_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerEndpointGroundingProviderFeatures],
        FieldMetadata(alias="endpointGroundingProviderFeatures"),
        pydantic.Field(alias="endpointGroundingProviderFeatures"),
    ] = None
    media_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeatures],
        FieldMetadata(alias="mediaGroundingProviderFeatures"),
        pydantic.Field(alias="mediaGroundingProviderFeatures"),
    ] = None
    podcast_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerPodcastGroundingProviderFeatures],
        FieldMetadata(alias="podcastGroundingProviderFeatures"),
        pydantic.Field(alias="podcastGroundingProviderFeatures"),
    ] = None
    provider_grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerProviderGroundingProviderFeatures],
        FieldMetadata(alias="providerGroundingProviderFeatures"),
        pydantic.Field(alias="providerGroundingProviderFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
