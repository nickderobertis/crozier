

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .school_attributes_induction_programme_choice import SchoolAttributesInductionProgrammeChoice


class SchoolAttributes(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the school
    """

    urn: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Unique Reference Number (URN) of the school
    """

    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicates which call-off contract funds this participant's training. 2021 indicates a participant that has started, or will start, their training in the 2021/22 academic year.
    """

    in_partnership: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the school already has an active partnership, if it is doing a provider-led training programme
    """

    induction_programme_choice: typing.Optional[SchoolAttributesInductionProgrammeChoice] = pydantic.Field(default=None)
    """
    The induction programme the school offers
    """

    expression_of_interest: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the school has expressed interest in doing a provider-led training programme for participants
    """

    induction_tutor_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the person nominated by this school to coordinate the registration of ECTs and mentors
    """

    induction_tutor_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The induction tutor's email address
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the school was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time a change was made to this school record by the DfE
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
