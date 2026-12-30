

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_metadata_column import TableMetadataColumn
from .table_metadata_row import TableMetadataRow


class TableMetadataSnapshot(UniversalBaseModel):
    """
    The exact table selected in the browser, without inferred prose.
    """

    columns: typing.List[TableMetadataColumn]
    rows: typing.List[TableMetadataRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
