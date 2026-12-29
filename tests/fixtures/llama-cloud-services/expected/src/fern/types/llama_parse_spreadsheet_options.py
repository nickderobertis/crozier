

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseSpreadsheetOptions(UniversalBaseModel):
    detect_sub_tables_in_sheets: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Detect and extract sub-tables within spreadsheet cells
    """

    force_formula_computation_in_sheets: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Force re-computation of spreadsheet cells containing formulas
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
