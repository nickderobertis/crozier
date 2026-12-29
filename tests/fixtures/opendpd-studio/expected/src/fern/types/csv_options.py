

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .csv_options_format import CsvOptionsFormat
from .csv_options_header import CsvOptionsHeader


class CsvOptions(UniversalBaseModel):
    format: typing.Optional[CsvOptionsFormat] = None
    header: typing.Optional[CsvOptionsHeader] = None
    mapping: typing.Optional[typing.Dict[str, int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
