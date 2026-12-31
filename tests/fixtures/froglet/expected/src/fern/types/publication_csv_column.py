

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_csv_column_type import PublicationCsvColumnType


class PublicationCsvColumn(UniversalBaseModel):
    name: str
    type: PublicationCsvColumnType
    nullable: typing.Optional[bool] = None
    indexed: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
