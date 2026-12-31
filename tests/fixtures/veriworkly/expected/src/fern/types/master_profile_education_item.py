

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileEducationItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    school: typing.Optional[str] = None
    degree: typing.Optional[str] = None
    field: typing.Optional[str] = None
    start_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startDate"), pydantic.Field(alias="startDate", description="YYYY")
    ] = None
    """
    YYYY
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endDate"), pydantic.Field(alias="endDate", description="YYYY")
    ] = None
    """
    YYYY
    """

    current: typing.Optional[bool] = None
    summary: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
