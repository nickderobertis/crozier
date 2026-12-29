

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_id import AssistantContextProviderId
from .assistant_grounding_provider_provider_signal_result import AssistantGroundingProviderProviderSignalResult


class AssistantGroundingRankerProviderGroundingProviderFeatures(UniversalBaseModel):
    """
    Features to be extracted from Provider GP for ranking in HGR. Next ID: 7
    """

    provider_cluster_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="providerClusterIds"),
        pydantic.Field(
            alias="providerClusterIds",
            description="Cluster IDs for the provider. This field is repeated because some providers can be associated with multiple clusters. PRR specific feature.",
        ),
    ] = None
    """
    Cluster IDs for the provider. This field is repeated because some providers can be associated with multiple clusters. PRR specific feature.
    """

    provider_id: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderId],
        FieldMetadata(alias="providerId"),
        pydantic.Field(
            alias="providerId", description="ProviderId for the provider in the binding set. PRR specific feature."
        ),
    ] = None
    """
    ProviderId for the provider in the binding set. PRR specific feature.
    """

    provider_signal_result: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingProviderProviderSignalResult],
        FieldMetadata(alias="providerSignalResult"),
        pydantic.Field(alias="providerSignalResult", description="Provider signals extracted from Provider GP."),
    ] = None
    """
    Provider signals extracted from Provider GP.
    """

    psl_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pslScore"),
        pydantic.Field(
            alias="pslScore",
            description="Provider quality score in the range [0,1] that can be used for ranking providers. Incorporates both policy rules and quality considerations.",
        ),
    ] = None
    """
    Provider quality score in the range [0,1] that can be used for ranking providers. Incorporates both policy rules and quality considerations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
