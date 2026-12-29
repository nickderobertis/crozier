

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extracted_region_summary import ExtractedRegionSummary
from .file import File
from .spreadsheet_parsing_config import SpreadsheetParsingConfig
from .status_enum import StatusEnum
from .worksheet_metadata import WorksheetMetadata


class SpreadsheetJob(UniversalBaseModel):
    """
    A spreadsheet parsing job
    """

    id: str = pydantic.Field()
    """
    The ID of the job
    """

    user_id: str = pydantic.Field()
    """
    The ID of the user
    """

    project_id: str = pydantic.Field()
    """
    The ID of the project
    """

    config: SpreadsheetParsingConfig = pydantic.Field()
    """
    Configuration for the parsing job
    """

    status: StatusEnum = pydantic.Field()
    """
    The status of the parsing job
    """

    created_at: str = pydantic.Field()
    """
    When the job was created
    """

    updated_at: str = pydantic.Field()
    """
    When the job was last updated
    """

    success: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the job completed successfully
    """

    regions: typing.Optional[typing.List[ExtractedRegionSummary]] = pydantic.Field(default=None)
    """
    All extracted regions (populated when job is complete)
    """

    worksheet_metadata: typing.Optional[typing.List[WorksheetMetadata]] = pydantic.Field(default=None)
    """
    Metadata for each processed worksheet (populated when job is complete)
    """

    errors: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Any errors encountered
    """

    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the input file
    """

    file: typing.Optional[File] = pydantic.Field(default=None)
    """
    The file that was parsed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
