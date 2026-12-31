

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_parsed_resume_education_item import AtsParsedResumeEducationItem
from .ats_parsed_resume_highest_degree import AtsParsedResumeHighestDegree
from .ats_parsed_resume_roles_item import AtsParsedResumeRolesItem


class AtsParsedResume(UniversalBaseModel):
    """
    The fields an applicant tracking system recovers from the document — the "what the ATS sees"
    view. Produced by the same deterministic pass as the scores, so it never costs a second scan.
    A blank employer or a missing date range is a column a recruiter's filter cannot match on,
    which is why the rows are returned verbatim rather than only summarised.
    """

    name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    links: typing.Optional[typing.List[str]] = None
    roles: typing.Optional[typing.List[AtsParsedResumeRolesItem]] = pydantic.Field(default=None)
    """
    One row per job, in the shape an ATS stores it.
    """

    education: typing.Optional[typing.List[AtsParsedResumeEducationItem]] = None
    skills: typing.Optional[typing.List[str]] = None
    months_of_experience: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="monthsOfExperience"),
        pydantic.Field(
            alias="monthsOfExperience",
            description="Calendar months covered by at least one role, so overlapping jobs are counted once.",
        ),
    ] = None
    """
    Calendar months covered by at least one role, so overlapping jobs are counted once.
    """

    highest_degree: typing_extensions.Annotated[
        typing.Optional[AtsParsedResumeHighestDegree],
        FieldMetadata(alias="highestDegree"),
        pydantic.Field(alias="highestDegree"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
