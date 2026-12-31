

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .document import Document
from .pagination import Pagination


class DocumentList(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of Documents returned.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[Document]], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ] = None
    pagination: typing.Optional[Pagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
