

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact import Contact


class ListContactsResponse(UniversalBaseModel):
    contacts_list: typing_extensions.Annotated[
        typing.List[Contact], FieldMetadata(alias="contactsList"), pydantic.Field(alias="contactsList")
    ]
    page_number: typing_extensions.Annotated[
        float, FieldMetadata(alias="pageNumber"), pydantic.Field(alias="pageNumber")
    ]
    page_size: typing_extensions.Annotated[float, FieldMetadata(alias="pageSize"), pydantic.Field(alias="pageSize")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
