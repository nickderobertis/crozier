

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .document_type import DocumentType


class DocumentMetadata(UniversalBaseModel):
    """
    Document metadata — the catalogue of selectable document types.
    """

    types: typing.Optional[typing.List[DocumentType]] = pydantic.Field(default=None)
    """
    Selectable document types
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
