

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_all_verifications_response_list_item import GetAllVerificationsResponseListItem


class GetAllVerificationsResponse(UniversalBaseModel):
    list_: typing_extensions.Annotated[
        typing.List[GetAllVerificationsResponseListItem], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
