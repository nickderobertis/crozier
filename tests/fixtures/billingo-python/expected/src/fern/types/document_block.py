

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .document_block_type import DocumentBlockType


class DocumentBlock(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    prefix: typing.Optional[str] = None
    custom_field1: typing.Optional[str] = None
    custom_field2: typing.Optional[str] = None
    type: typing.Optional[DocumentBlockType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
