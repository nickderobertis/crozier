

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_render_root_sheet_id_sheets_value_view_box import TopologyRenderRootSheetIdSheetsValueViewBox


class TopologyRenderRootSheetIdSheetsValue(UniversalBaseModel):
    svg: str
    css: str
    view_box: typing_extensions.Annotated[
        TopologyRenderRootSheetIdSheetsValueViewBox, FieldMetadata(alias="viewBox"), pydantic.Field(alias="viewBox")
    ]
    label: str
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
