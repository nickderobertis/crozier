

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .stage_event import StageEvent


class Application(UniversalBaseModel):
    """
    A tracked job application. `tailored_cv_ref` is the locked `StoredCV.id`; `job_title` is
    server-resolved (request title, else the CV's `cv_labels` title) so it's never blank. `stage` is
    the current stage (one of `stages`); `events` is the append-only timeline.
    """

    applied_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="appliedAt"), pydantic.Field(alias="appliedAt")
    ]
    company: typing.Optional[str] = None
    events: typing.Optional[typing.List[StageEvent]] = None
    id: str
    job_title: typing_extensions.Annotated[str, FieldMetadata(alias="jobTitle"), pydantic.Field(alias="jobTitle")]
    job_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobUrl"), pydantic.Field(alias="jobUrl")
    ] = None
    recruiter_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="recruiterEmail"), pydantic.Field(alias="recruiterEmail")
    ] = None
    recruiter_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="recruiterName"), pydantic.Field(alias="recruiterName")
    ] = None
    stage: str
    stages: typing.Optional[typing.List[str]] = None
    tailored_cv_ref: typing_extensions.Annotated[
        str, FieldMetadata(alias="tailoredCvRef"), pydantic.Field(alias="tailoredCvRef")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
