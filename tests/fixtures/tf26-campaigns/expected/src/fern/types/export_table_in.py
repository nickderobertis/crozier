

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_column_in import ExportColumnIn
from .export_row_in import ExportRowIn


class ExportTableIn(UniversalBaseModel):
    """
    A table as the user is looking at it.
    """

    title: typing.Optional[str] = None
    subtitle: typing.Optional[str] = None
    note: typing.Optional[str] = None
    columns: typing.List[ExportColumnIn]
    rows: typing.List[ExportRowIn]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
