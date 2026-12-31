

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_messages_response_data import GetMessagesResponseData
from .message import Message


class GetMessagesResponse(UniversalBaseModel):
    messages: typing.List[Message]
    data: GetMessagesResponseData
    page: float
    quantity_per_page: typing_extensions.Annotated[
        float, FieldMetadata(alias="quantityPerPage"), pydantic.Field(alias="quantityPerPage")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
