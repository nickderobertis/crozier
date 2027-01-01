

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .add_topology_source_data_source_id_link_contribution import AddTopologySourceDataSourceIdLinkContribution
from .add_topology_source_data_source_id_node_contribution import AddTopologySourceDataSourceIdNodeContribution
from .add_topology_source_data_source_id_purpose import AddTopologySourceDataSourceIdPurpose
from .add_topology_source_data_source_id_sync_mode import AddTopologySourceDataSourceIdSyncMode


class AddTopologySourceDataSourceId(UniversalBaseModel):
    data_source_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="dataSourceId"), pydantic.Field(alias="dataSourceId")
    ]
    purpose: AddTopologySourceDataSourceIdPurpose
    sync_mode: typing_extensions.Annotated[
        typing.Optional[AddTopologySourceDataSourceIdSyncMode],
        FieldMetadata(alias="syncMode"),
        pydantic.Field(alias="syncMode"),
    ] = None
    priority: typing.Optional[int] = None
    options_json: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="optionsJson"), pydantic.Field(alias="optionsJson")
    ] = None
    node_contribution: typing_extensions.Annotated[
        typing.Optional[AddTopologySourceDataSourceIdNodeContribution],
        FieldMetadata(alias="nodeContribution"),
        pydantic.Field(alias="nodeContribution"),
    ] = None
    link_contribution: typing_extensions.Annotated[
        typing.Optional[AddTopologySourceDataSourceIdLinkContribution],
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
