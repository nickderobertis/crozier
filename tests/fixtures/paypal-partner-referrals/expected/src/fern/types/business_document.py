

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .business_document_type import BusinessDocumentType
from .document import Document


class BusinessDocument(Document):
    type: typing.Optional[BusinessDocumentType] = pydantic.Field(default=None)
    """
    The actual type of the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
