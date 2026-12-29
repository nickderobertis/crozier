

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpreadsheetParsingConfig(UniversalBaseModel):
    """
    Configuration for spreadsheet parsing and region extraction
    """

    sheet_names: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The names of the sheets to extract regions from. If empty, all sheets will be processed.
    """

    include_hidden_cells: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to include hidden cells when extracting regions from the spreadsheet.
    """

    extraction_range: typing.Optional[str] = pydantic.Field(default=None)
    """
    A1 notation of the range to extract a single region from. If None, the entire sheet is used.
    """

    generate_additional_metadata: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to generate additional metadata (title, description) for each extracted region.
    """

    use_experimental_processing: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enables experimental processing. Accuracy may be impacted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
