

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_composition_mode import TopologyCompositionMode
from .topology_scope import TopologyScope
from .topology_scope_mode import TopologyScopeMode


class Topology(UniversalBaseModel):
    id: str
    name: str
    composition_mode: typing_extensions.Annotated[
        TopologyCompositionMode, FieldMetadata(alias="compositionMode"), pydantic.Field(alias="compositionMode")
    ]
    scope_mode: typing_extensions.Annotated[
        TopologyScopeMode, FieldMetadata(alias="scopeMode"), pydantic.Field(alias="scopeMode")
    ]
    scope_source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="scopeSourceId"), pydantic.Field(alias="scopeSourceId")
    ] = None
    scope: TopologyScope
    metrics_source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="metricsSourceId"), pydantic.Field(alias="metricsSourceId")
    ] = None
    mapping_json: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mappingJson"), pydantic.Field(alias="mappingJson")
    ] = None
    share_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="shareToken"), pydantic.Field(alias="shareToken")
    ] = None
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
