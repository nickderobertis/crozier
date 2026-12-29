

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blue_ginger_client_visible_proto_blue_ginger_supported_services import (
    BlueGingerClientVisibleProtoBlueGingerSupportedServices,
)
from .geo_ondemand_assistant_supported_actions import GeoOndemandAssistantSupportedActions


class QualityDialogManagerExternalIds(UniversalBaseModel):
    """
    Various external IDs that we may have for a given LocalResult. These IDs can map to the corresponding result in other Google systems (KnowledgeGraph) or in third-party systems (OpenTable).
    """

    blue_ginger_supported_services: typing_extensions.Annotated[
        typing.Optional[BlueGingerClientVisibleProtoBlueGingerSupportedServices],
        FieldMetadata(alias="blueGingerSupportedServices"),
        pydantic.Field(
            alias="blueGingerSupportedServices",
            description="This field tells us whether this LocalResult supports any of the services that Blue Ginger offers.",
        ),
    ] = None
    """
    This field tells us whether this LocalResult supports any of the services that Blue Ginger offers.
    """

    knowledge_graph_mid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="knowledgeGraphMid"), pydantic.Field(alias="knowledgeGraphMid")
    ] = None
    madden_supported_actions: typing_extensions.Annotated[
        typing.Optional[GeoOndemandAssistantSupportedActions],
        FieldMetadata(alias="maddenSupportedActions"),
        pydantic.Field(
            alias="maddenSupportedActions",
            description="Google-internal actions supported by go/madden for this LocalResult.",
        ),
    ] = None
    """
    Google-internal actions supported by go/madden for this LocalResult.
    """

    open_table_restaurant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="openTableRestaurantId"),
        pydantic.Field(alias="openTableRestaurantId"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
