

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.timesheet import Timesheet


class GetTimesheetsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[Timesheet]] = None
    total: typing.Optional[int] = None
    page: typing.Optional[int] = None
    next_page: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nextPage"), pydantic.Field(alias="nextPage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
