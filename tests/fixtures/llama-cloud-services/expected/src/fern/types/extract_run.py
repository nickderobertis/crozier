

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extract_config import ExtractConfig
from .extract_run_data import ExtractRunData
from .extract_run_data_schema_value import ExtractRunDataSchemaValue
from .extract_run_extraction_metadata_value import ExtractRunExtractionMetadataValue
from .extract_state import ExtractState
from .file import File


class ExtractRun(UniversalBaseModel):
    """
    Schema for an extraction run.
    """

    id: str = pydantic.Field()
    """
    The id of the extraction run
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    The id of the project that the extraction run belongs to
    """

    extraction_agent_id: str = pydantic.Field()
    """
    The id of the extraction agent
    """

    data_schema: typing.Dict[str, typing.Optional[ExtractRunDataSchemaValue]] = pydantic.Field()
    """
    The schema used for extraction
    """

    config: ExtractConfig = pydantic.Field()
    """
    The config used for extraction
    """

    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the file that the extract was extracted from
    """

    file: typing.Optional[File] = pydantic.Field(default=None)
    """
    [DEPRECATED] The file that the extract was extracted from
    """

    status: ExtractState = pydantic.Field()
    """
    The status of the extraction run
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    The error that occurred during extraction
    """

    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the job that the extraction run belongs to
    """

    data: typing.Optional[ExtractRunData] = pydantic.Field(default=None)
    """
    The data extracted from the file
    """

    extraction_metadata: typing.Optional[typing.Dict[str, typing.Optional[ExtractRunExtractionMetadataValue]]] = (
        pydantic.Field(default=None)
    )
    """
    The metadata extracted from the file
    """

    from_ui: bool = pydantic.Field()
    """
    Whether this extraction run was triggered from the UI
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
