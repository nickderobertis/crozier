

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_csv_column import PublicationCsvColumn


class PublicationCsvSchema(UniversalBaseModel):
    collection: str
    columns: typing.List[PublicationCsvColumn] = pydantic.Field()
    """
    Ordered CSV header and types; at least one column must set indexed=true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
