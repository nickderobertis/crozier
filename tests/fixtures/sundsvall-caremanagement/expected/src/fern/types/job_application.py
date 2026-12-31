

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JobApplication(UniversalBaseModel):
    """
    A job application reported by the applicant or co-applicant.
    """

    person: typing.Optional[str] = pydantic.Field(default=None)
    """
    Which person submitted the job application
    """

    application_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="applicationDate"),
        pydantic.Field(alias="applicationDate", description="The date the job application was submitted"),
    ] = None
    """
    The date the job application was submitted
    """

    job_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTitle"),
        pydantic.Field(alias="jobTitle", description="The job title applied for"),
    ] = None
    """
    The job title applied for
    """

    employer_and_place: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="employerAndPlace"),
        pydantic.Field(alias="employerAndPlace", description="Employer and place of work"),
    ] = None
    """
    Employer and place of work
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
