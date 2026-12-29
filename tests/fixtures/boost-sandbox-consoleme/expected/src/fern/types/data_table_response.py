

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DataTableResponse(UniversalBaseModel):
    total_count: typing_extensions.Annotated[int, FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount")]
    filtered_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="filteredCount"), pydantic.Field(alias="filteredCount")
    ]
    data: typing.List[typing.Dict[str, typing.Any]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
