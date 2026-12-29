

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extract_schema_generate_response_data_schema_value import ExtractSchemaGenerateResponseDataSchemaValue


class ExtractSchemaGenerateResponse(UniversalBaseModel):
    """
    Response schema for schema generation.
    """

    data_schema: typing.Dict[str, typing.Optional[ExtractSchemaGenerateResponseDataSchemaValue]] = pydantic.Field()
    """
    The generated JSON schema
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
