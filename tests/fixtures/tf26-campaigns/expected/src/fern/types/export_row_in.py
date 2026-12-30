

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_cell_in import ExportCellIn


class ExportRowIn(UniversalBaseModel):
    """
    One row. `cells` is parallel to `columns` -- one entry each, in order.
    """

    cells: typing.List[ExportCellIn]
    cite_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where this row came from. Becomes the appended source column: a rate without its source is a number nobody can check.
    """

    cite_note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Why that source supports the row.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
