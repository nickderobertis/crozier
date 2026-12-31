

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .disc_report_facts import DiscReportFacts


class DiscItemFacts(UniversalBaseModel):
    dvdvob_set: typing_extensions.Annotated[str, FieldMetadata(alias="DVDVOBSet"), pydantic.Field(alias="DVDVOBSet")]
    duration_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="DurationSeconds"), pydantic.Field(alias="DurationSeconds")
    ]
    id: typing_extensions.Annotated[str, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    reports: typing_extensions.Annotated[
        typing.List[DiscReportFacts], FieldMetadata(alias="Reports"), pydantic.Field(alias="Reports")
    ]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
