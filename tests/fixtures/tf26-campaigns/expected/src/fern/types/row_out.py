

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .row_out_cells_value import RowOutCellsValue


class RowOut(UniversalBaseModel):
    cells: typing.Dict[str, typing.Optional[RowOutCellsValue]]
    cite_url: typing.Optional[str] = None
    cite_note: typing.Optional[str] = pydantic.Field(default=None)
    """
    The pipeline's own note on why this source supports the row — shown as a hover title on the citation link, not a second dashboard.
    """

    offers: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this bank offers the thing at all. Read here rather than in the browser because the producer answers it in a column it names itself — 93 different names across the pool, and in some tables no column at all. `null` means nothing in the row settles it, which is not the same as `false`: an unclassified row stays in the table.
    """

    cell_notes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Column key -> a note to hover on that one cell. Carries the full validity window behind the verdict chip, so a table already running to 22 columns does not need a second date column to show a start date.
    """

    cell_tones: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Column key -> the tone its badge cell carries ('neutral' | 'ok' | 'warn' | 'bad'). Sent as data because only this layer knows which of its own values is the good one; the table renderer draws badges for every producer and cannot infer it from the string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
