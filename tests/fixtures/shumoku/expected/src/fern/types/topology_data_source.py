

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_source import DataSource
from .topology_data_source_link_contribution import TopologyDataSourceLinkContribution
from .topology_data_source_node_contribution import TopologyDataSourceNodeContribution
from .topology_data_source_purpose import TopologyDataSourcePurpose
from .topology_data_source_sync_mode import TopologyDataSourceSyncMode


class TopologyDataSource(UniversalBaseModel):
    id: str
    topology_id: typing_extensions.Annotated[str, FieldMetadata(alias="topologyId"), pydantic.Field(alias="topologyId")]
    data_source_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="dataSourceId"), pydantic.Field(alias="dataSourceId")
    ]
    purpose: TopologyDataSourcePurpose
    sync_mode: typing_extensions.Annotated[
        TopologyDataSourceSyncMode, FieldMetadata(alias="syncMode"), pydantic.Field(alias="syncMode")
    ]
    webhook_secret: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webhookSecret"), pydantic.Field(alias="webhookSecret")
    ] = None
    last_synced_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastSyncedAt"), pydantic.Field(alias="lastSyncedAt")
    ] = None
    priority: int
    options_json: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="optionsJson"), pydantic.Field(alias="optionsJson")
    ] = None
    node_contribution: typing_extensions.Annotated[
        TopologyDataSourceNodeContribution,
        FieldMetadata(alias="nodeContribution"),
        pydantic.Field(alias="nodeContribution"),
    ]
    link_contribution: typing_extensions.Annotated[
        TopologyDataSourceLinkContribution,
        FieldMetadata(alias="linkContribution"),
        pydantic.Field(alias="linkContribution"),
    ]
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    data_source: typing_extensions.Annotated[
        typing.Optional[DataSource], FieldMetadata(alias="dataSource"), pydantic.Field(alias="dataSource")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
