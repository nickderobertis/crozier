

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_metadata_row_cells_value import TableMetadataRowCellsValue


class TableMetadataRow(UniversalBaseModel):
    cells: typing.Dict[str, typing.Optional[TableMetadataRowCellsValue]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
