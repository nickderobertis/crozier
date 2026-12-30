

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_cell_in_value import ExportCellInValue


class ExportCellIn(UniversalBaseModel):
    """
    One cell: the datum, and the text the screen showed for it.
    """

    value: typing.Optional[ExportCellInValue] = pydantic.Field(default=None)
    """
    The raw datum. XLSX writes this, so the column stays arithmetic.
    """

    display: typing.Optional[str] = pydantic.Field(default=None)
    """
    What the table drew, already formatted by `cellDisplayText`. PDF and DOCX write this, so the page reads exactly like the screen.
    """

    href: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link cells, and the source column.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cell's hover note, if it has one.
    """

    tone: typing.Optional[str] = pydantic.Field(default=None)
    """
    A badge cell's state: neutral | ok | warn | bad.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
