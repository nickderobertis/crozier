

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseTablesAsSpreadsheetOptions(UniversalBaseModel):
    enable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this option is enabled
    """

    guess_sheet_name: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Automatically guess sheet names when exporting tables
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
