

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetUsersProfileResponseDataStats(UniversalBaseModel):
    collections_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionsCount"), pydantic.Field(alias="collectionsCount")
    ] = None
    documents_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="documentsCount"), pydantic.Field(alias="documentsCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
