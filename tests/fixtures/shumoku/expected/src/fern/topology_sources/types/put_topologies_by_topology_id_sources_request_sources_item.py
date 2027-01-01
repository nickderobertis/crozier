

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_topologies_by_topology_id_sources_request_sources_item_link_contribution import (
    PutTopologiesByTopologyIdSourcesRequestSourcesItemLinkContribution,
)
from .put_topologies_by_topology_id_sources_request_sources_item_node_contribution import (
    PutTopologiesByTopologyIdSourcesRequestSourcesItemNodeContribution,
)
from .put_topologies_by_topology_id_sources_request_sources_item_purpose import (
    PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose,
)
from .put_topologies_by_topology_id_sources_request_sources_item_sync_mode import (
    PutTopologiesByTopologyIdSourcesRequestSourcesItemSyncMode,
)


class PutTopologiesByTopologyIdSourcesRequestSourcesItem(UniversalBaseModel):
    data_source_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="dataSourceId"), pydantic.Field(alias="dataSourceId")
    ]
    purpose: PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose
    sync_mode: typing_extensions.Annotated[
        typing.Optional[PutTopologiesByTopologyIdSourcesRequestSourcesItemSyncMode],
        FieldMetadata(alias="syncMode"),
        pydantic.Field(alias="syncMode"),
    ] = None
    priority: typing.Optional[int] = None
    options_json: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="optionsJson"), pydantic.Field(alias="optionsJson")
    ] = None
    node_contribution: typing_extensions.Annotated[
        typing.Optional[PutTopologiesByTopologyIdSourcesRequestSourcesItemNodeContribution],
        FieldMetadata(alias="nodeContribution"),
        pydantic.Field(alias="nodeContribution"),
    ] = None
    link_contribution: typing_extensions.Annotated[
        typing.Optional[PutTopologiesByTopologyIdSourcesRequestSourcesItemLinkContribution],
        FieldMetadata(alias="linkContribution"),
        pydantic.Field(alias="linkContribution"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
