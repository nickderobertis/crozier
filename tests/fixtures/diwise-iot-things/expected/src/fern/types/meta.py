

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Meta(UniversalBaseModel):
    total_records: typing_extensions.Annotated[
        int, FieldMetadata(alias="totalRecords"), pydantic.Field(alias="totalRecords")
    ]
    offset: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
