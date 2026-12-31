

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .io_schema_descriptor_direction import IoSchemaDescriptorDirection
from .io_schema_descriptor_format import IoSchemaDescriptorFormat


class IoSchemaDescriptor(UniversalBaseModel):
    direction: IoSchemaDescriptorDirection
    format: IoSchemaDescriptorFormat
    schema_uri: str
    schema_hash: typing.Optional[str] = None
    validation_rules: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
