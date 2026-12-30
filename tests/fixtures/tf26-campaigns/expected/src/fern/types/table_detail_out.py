

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .column_out import ColumnOut
from .row_out import RowOut


class TableDetailOut(UniversalBaseModel):
    """
    Shaped exactly like the frontend's `TableProps` (`UI/src/lib/contract.ts`)
    so it can be spread straight into `<TableWidget />` with no translation
    layer on the client.
    """

    id: str
    title: str
    subtitle: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    columns: typing.List[ColumnOut]
    rows: typing.List[RowOut]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
