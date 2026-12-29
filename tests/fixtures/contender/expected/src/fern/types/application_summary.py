

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApplicationSummary(UniversalBaseModel):
    """
    A lightweight row for the tracker list — enough to label, badge the stage, and open the
    detail without shipping the full timeline. `applied_at` is the stored time (UTC on the wire).
    """

    applied_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="appliedAt"), pydantic.Field(alias="appliedAt")
    ]
    company: typing.Optional[str] = None
    cv_id: typing_extensions.Annotated[str, FieldMetadata(alias="cvId"), pydantic.Field(alias="cvId")]
    id: str
    job_title: typing_extensions.Annotated[str, FieldMetadata(alias="jobTitle"), pydantic.Field(alias="jobTitle")]
    stage: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
