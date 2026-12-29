

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .data_source_reader_version_metadata_reader_version import DataSourceReaderVersionMetadataReaderVersion


class DataSourceReaderVersionMetadata(UniversalBaseModel):
    reader_version: typing.Optional[DataSourceReaderVersionMetadataReaderVersion] = pydantic.Field(default=None)
    """
    The version of the reader to use for this data source.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
