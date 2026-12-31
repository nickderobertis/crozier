

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_display_settings_edge_style import TopologyDisplaySettingsEdgeStyle
from .topology_display_settings_spline_mode import TopologyDisplaySettingsSplineMode


class TopologyDisplaySettings(UniversalBaseModel):
    edge_style: typing_extensions.Annotated[
        TopologyDisplaySettingsEdgeStyle, FieldMetadata(alias="edgeStyle"), pydantic.Field(alias="edgeStyle")
    ]
    spline_mode: typing_extensions.Annotated[
        TopologyDisplaySettingsSplineMode, FieldMetadata(alias="splineMode"), pydantic.Field(alias="splineMode")
    ]
    hide_disconnected: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hideDisconnected"), pydantic.Field(alias="hideDisconnected")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
