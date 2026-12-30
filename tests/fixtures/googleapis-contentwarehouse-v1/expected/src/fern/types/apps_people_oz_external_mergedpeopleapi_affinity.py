

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_affinity_affinity_type import (
    AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType,
)
from .apps_people_oz_external_mergedpeopleapi_affinity_container_type import (
    AppsPeopleOzExternalMergedpeopleapiAffinityContainerType,
)
from .social_graph_wire_proto_peopleapi_affinity_metadata import SocialGraphWireProtoPeopleapiAffinityMetadata


class AppsPeopleOzExternalMergedpeopleapiAffinity(UniversalBaseModel):
    """
    Similar to social.graph.storage.Affinity, but pared down to what the clients of the People API are interested in.
    """

    affinity_metadata: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiAffinityMetadata],
        FieldMetadata(alias="affinityMetadata"),
        pydantic.Field(alias="affinityMetadata", description="Contains extra ranking information returned by DAS."),
    ] = None
    """
    Contains extra ranking information returned by DAS.
    """

    affinity_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAffinityAffinityType],
        FieldMetadata(alias="affinityType"),
        pydantic.Field(alias="affinityType"),
    ] = None
    container_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="containerId"),
        pydantic.Field(alias="containerId", description="The ID of the container"),
    ] = None
    """
    The ID of the container
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAffinityContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="The type of container to which this affinity applies"),
    ] = None
    """
    The type of container to which this affinity applies
    """

    logging_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="loggingId"),
        pydantic.Field(
            alias="loggingId",
            description="Used to log events for this affinity value, for disco diagnostic-purposes. See go/disco-diagnostics.",
        ),
    ] = None
    """
    Used to log events for this affinity value, for disco diagnostic-purposes. See go/disco-diagnostics.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    Affinity value. Frequently represented as an inverse ranking, sometimes with additional data encoded. If data_formats.affinity_formats.score_format is set to RAW_SCORE then the value will be the score returned by DAS.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
