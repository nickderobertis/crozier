

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BaseCollectionPaginationCountResponse(UniversalBaseModel):
    odata_next_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.nextLink"), pydantic.Field(alias="@odata.nextLink")
    ] = None
    odata_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="@odata.count"), pydantic.Field(alias="@odata.count")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
