

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_person_row_origin import NormPersonRowOrigin
from .norm_person_row_role import NormPersonRowRole


class NormPersonRow(UniversalBaseModel):
    """
    One person row of the calculation draft (household member, process vs caseworker days).
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The row id
    """

    origin: typing.Optional[NormPersonRowOrigin] = pydantic.Field(default=None)
    """
    Who created the row: the process or a caseworker
    """

    position: typing.Optional[int] = pydantic.Field(default=None)
    """
    Stable 0-based position of the row within its section; assigned on creation and kept across refreshes so the row stays in place
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(alias="partyId", description="The party id of the household member"),
    ] = None
    """
    The party id of the household member
    """

    role: typing.Optional[NormPersonRowRole] = pydantic.Field(default=None)
    """
    The role of the household member
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the household member
    """

    process_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="processDays"),
        pydantic.Field(alias="processDays", description="The number of days in the home the process derived"),
    ] = None
    """
    The number of days in the home the process derived
    """

    caseworker_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="caseworkerDays"),
        pydantic.Field(
            alias="caseworkerDays",
            description="The number of days a caseworker decided; overrides the process value when set",
        ),
    ] = None
    """
    The number of days a caseworker decided; overrides the process value when set
    """

    effective_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="effectiveDays"),
        pydantic.Field(
            alias="effectiveDays",
            description="The number of days actually used (caseworker value when set, otherwise process value)",
        ),
    ] = None
    """
    The number of days actually used (caseworker value when set, otherwise process value)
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

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the row is soft-deleted (excluded from the calculation, not resurrected by the daily refresh)
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text note
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the row was created
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the row was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
