

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileExperienceItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    company: typing.Optional[str] = None
    role: typing.Optional[str] = None
    location: typing.Optional[str] = None
    start_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startDate"), pydantic.Field(alias="startDate", description="YYYY-MM")
    ] = None
    """
    YYYY-MM
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endDate"), pydantic.Field(alias="endDate", description="YYYY-MM")
    ] = None
    """
    YYYY-MM
    """

    current: typing.Optional[bool] = None
    summary: typing.Optional[str] = None
    highlights: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
