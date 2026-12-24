

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...core.serialization import FieldMetadata
from ...types.document import Document


class GetSearchDocumentsIdResponseData(Document):
    content: typing.Optional[str] = None
    collection_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="collectionName"), pydantic.Field(alias="collectionName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
