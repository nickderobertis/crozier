

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExportValueColumn(UniversalBaseModel):
    """
    One run-context column an export can carry.

    ``group`` is which family it came from, used to lay out a column picker.
    ``runs_with_value`` is how many runs in the selection have a non-empty cell.
    ``always_included`` marks the identity columns, which every frame emits.
    """

    key: str
    label: str
    group: str
    runs_with_value: int
    always_included: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
