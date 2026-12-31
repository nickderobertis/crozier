

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HolidayBulkImportResponse(UniversalBaseModel):
    message: str
    imported: int
    years_affected: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="yearsAffected"), pydantic.Field(alias="yearsAffected")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
