

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fast_application_response_message_item import FastApplicationResponseMessageItem
from .links_definition import LinksDefinition


class FastApplicationResponse(UniversalBaseModel):
    """
    The response message when performing Application operations.
    """

    links: typing_extensions.Annotated[
        typing.Optional[LinksDefinition], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    code: int
    request_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="requestId"), pydantic.Field(alias="requestId")
    ] = None
    message: typing.List[FastApplicationResponseMessageItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
