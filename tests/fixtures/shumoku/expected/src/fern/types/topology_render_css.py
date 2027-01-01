

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_render_css_view_box import TopologyRenderCssViewBox


class TopologyRenderCss(UniversalBaseModel):
    id: str
    name: str
    hierarchical: bool
    svg: str
    css: str
    view_box: typing_extensions.Annotated[
        TopologyRenderCssViewBox, FieldMetadata(alias="viewBox"), pydantic.Field(alias="viewBox")
    ]
    node_count: typing_extensions.Annotated[int, FieldMetadata(alias="nodeCount"), pydantic.Field(alias="nodeCount")]
    edge_count: typing_extensions.Annotated[int, FieldMetadata(alias="edgeCount"), pydantic.Field(alias="edgeCount")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
