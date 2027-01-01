

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_csv_schema import PublicationCsvSchema
from .publication_data_source_format import PublicationDataSourceFormat


class PublicationDataSource(UniversalBaseModel):
    format: PublicationDataSourceFormat
    content_base64: str = pydantic.Field()
    """
    Canonical padded base64; decoded bytes are limited to 16 MiB.
    """

    csv_schema: typing.Optional[PublicationCsvSchema] = pydantic.Field(default=None)
    """
    Required only when format=csv and rejected for JSON/SQLite.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
