

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExtractedEducation(UniversalBaseModel):
    area: str
    end_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endDate"), pydantic.Field(alias="endDate")
    ] = None
    evidence: typing.Optional[str] = None
    institution: str
    start_date: typing_extensions.Annotated[str, FieldMetadata(alias="startDate"), pydantic.Field(alias="startDate")]
    study_type: typing_extensions.Annotated[str, FieldMetadata(alias="studyType"), pydantic.Field(alias="studyType")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
