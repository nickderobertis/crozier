

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_render_root_sheet_id_sheets_value import TopologyRenderRootSheetIdSheetsValue


class TopologyRenderRootSheetId(UniversalBaseModel):
    id: str
    name: str
    hierarchical: bool
    sheets: typing.Dict[str, TopologyRenderRootSheetIdSheetsValue]
    root_sheet_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="rootSheetId"), pydantic.Field(alias="rootSheetId")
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
