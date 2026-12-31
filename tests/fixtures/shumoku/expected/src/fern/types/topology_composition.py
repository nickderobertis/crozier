

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_composition_composition_mode import TopologyCompositionCompositionMode
from .topology_composition_scope import TopologyCompositionScope
from .topology_composition_scope_mode import TopologyCompositionScopeMode


class TopologyComposition(UniversalBaseModel):
    scope_mode: typing_extensions.Annotated[
        TopologyCompositionScopeMode, FieldMetadata(alias="scopeMode"), pydantic.Field(alias="scopeMode")
    ]
    scope_source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="scopeSourceId"), pydantic.Field(alias="scopeSourceId")
    ] = None
    scope: TopologyCompositionScope
    composition_mode: typing_extensions.Annotated[
        TopologyCompositionCompositionMode,
        FieldMetadata(alias="compositionMode"),
        pydantic.Field(alias="compositionMode"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
