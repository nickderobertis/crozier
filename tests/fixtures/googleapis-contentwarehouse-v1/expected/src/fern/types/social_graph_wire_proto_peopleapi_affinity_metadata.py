

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_wire_proto_peopleapi_affinity_metadata_client_interaction_info import (
    SocialGraphWireProtoPeopleapiAffinityMetadataClientInteractionInfo,
)
from .social_graph_wire_proto_peopleapi_affinity_metadata_cloud_device_data_info import (
    SocialGraphWireProtoPeopleapiAffinityMetadataCloudDeviceDataInfo,
)
from .social_graph_wire_proto_peopleapi_affinity_metadata_suggestion_confidence import (
    SocialGraphWireProtoPeopleapiAffinityMetadataSuggestionConfidence,
)


class SocialGraphWireProtoPeopleapiAffinityMetadata(UniversalBaseModel):
    """
    Extra ranking info returned with affinity data. This info is returned by DAS and passed to PAPI clients (Yenta), where it is used for ranking and filtering device and server suggestions together.
    """

    client_interaction_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiAffinityMetadataClientInteractionInfo],
        FieldMetadata(alias="clientInteractionInfo"),
        pydantic.Field(alias="clientInteractionInfo", description="Information regarding client interactions."),
    ] = None
    """
    Information regarding client interactions.
    """

    cloud_device_data_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiAffinityMetadataCloudDeviceDataInfo],
        FieldMetadata(alias="cloudDeviceDataInfo"),
        pydantic.Field(
            alias="cloudDeviceDataInfo", description="Device information about the candidate available in the cloud."
        ),
    ] = None
    """
    Device information about the candidate available in the cloud.
    """

    cloud_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cloudScore"),
        pydantic.Field(alias="cloudScore", description="Affinity score for the cloud contact."),
    ] = None
    """
    Affinity score for the cloud contact.
    """

    suggestion_confidence: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiAffinityMetadataSuggestionConfidence],
        FieldMetadata(alias="suggestionConfidence"),
        pydantic.Field(
            alias="suggestionConfidence", description="Indicator of the confidence in suggestion relevance."
        ),
    ] = None
    """
    Indicator of the confidence in suggestion relevance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
