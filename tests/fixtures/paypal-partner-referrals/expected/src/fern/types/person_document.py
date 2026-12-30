

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .document import Document
from .person_document_type import PersonDocumentType


class PersonDocument(Document):
    type: typing.Optional[PersonDocumentType] = pydantic.Field(default=None)
    """
    The actual type of the document. It could be `ID_CARD`, `PASSPORT`, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
