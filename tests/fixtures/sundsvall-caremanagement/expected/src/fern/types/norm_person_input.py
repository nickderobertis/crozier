

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_person_input_role import NormPersonInputRole


class NormPersonInput(UniversalBaseModel):
    """
    What a caseworker sends to add or patch a person row (identity + caseworker-writable fields only).
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(alias="partyId", description="The party id of the household member"),
    ] = None
    """
    The party id of the household member
    """

    role: typing.Optional[NormPersonInputRole] = pydantic.Field(default=None)
    """
    The role of the household member
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the household member
    """

    caseworker_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="caseworkerDays"),
        pydantic.Field(alias="caseworkerDays", description="The number of days the caseworker decided"),
    ] = None
    """
    The number of days the caseworker decided
    """

    included: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the household member is included in the norm
    """

    deviation_from_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="deviationFromDate"),
        pydantic.Field(
            alias="deviationFromDate", description="The start date of the member's deviation from the household"
        ),
    ] = None
    """
    The start date of the member's deviation from the household
    """

    deviation_to_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="deviationToDate"),
        pydantic.Field(
            alias="deviationToDate", description="The end date of the member's deviation from the household"
        ),
    ] = None
    """
    The end date of the member's deviation from the household
    """

    norm_interval: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normInterval"),
        pydantic.Field(alias="normInterval", description="The norm interval applied to the member"),
    ] = None
    """
    The norm interval applied to the member
    """

    job_stimulus_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="jobStimulusAmount"),
        pydantic.Field(alias="jobStimulusAmount", description="The job stimulus amount applied to the member"),
    ] = None
    """
    The job stimulus amount applied to the member
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text note
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
