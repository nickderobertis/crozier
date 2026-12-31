

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_income_row_origin import NormIncomeRowOrigin


class NormIncomeRow(UniversalBaseModel):
    """
    One income row of the calculation draft (FamilyCare income type with applicant/co-applicant sides, process vs caseworker amounts).
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The row id
    """

    origin: typing.Optional[NormIncomeRowOrigin] = pydantic.Field(default=None)
    """
    Who created the row: the process or a caseworker
    """

    position: typing.Optional[int] = pydantic.Field(default=None)
    """
    Stable 0-based position of the row within its section; assigned on creation and kept across refreshes so the row stays in place
    """

    type_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="typeId"),
        pydantic.Field(alias="typeId", description="The FamilyCare income-type id"),
    ] = None
    """
    The FamilyCare income-type id
    """

    type_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeName"),
        pydantic.Field(alias="typeName", description="The FamilyCare income-type name"),
    ] = None
    """
    The FamilyCare income-type name
    """

    applicant_process_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="applicantProcessAmount"),
        pydantic.Field(
            alias="applicantProcessAmount",
            description="The amount the process decided for the applicant (from the classified SSBTEK income)",
        ),
    ] = None
    """
    The amount the process decided for the applicant (from the classified SSBTEK income)
    """

    applicant_caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="applicantCaseworkerAmount"),
        pydantic.Field(
            alias="applicantCaseworkerAmount",
            description="The amount a caseworker decided for the applicant; overrides the process amount when set",
        ),
    ] = None
    """
    The amount a caseworker decided for the applicant; overrides the process amount when set
    """

    applicant_effective_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="applicantEffectiveAmount"),
        pydantic.Field(
            alias="applicantEffectiveAmount",
            description="The amount actually used for the applicant (caseworker amount when set, otherwise process amount)",
        ),
    ] = None
    """
    The amount actually used for the applicant (caseworker amount when set, otherwise process amount)
    """

    applicant_amount_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="applicantAmountDate"),
        pydantic.Field(alias="applicantAmountDate", description="The date the applicant amount is attributed to"),
    ] = None
    """
    The date the applicant amount is attributed to
    """

    coapplicant_process_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coapplicantProcessAmount"),
        pydantic.Field(
            alias="coapplicantProcessAmount",
            description="The amount the process decided for the co-applicant (from the classified SSBTEK income)",
        ),
    ] = None
    """
    The amount the process decided for the co-applicant (from the classified SSBTEK income)
    """

    coapplicant_caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coapplicantCaseworkerAmount"),
        pydantic.Field(
            alias="coapplicantCaseworkerAmount",
            description="The amount a caseworker decided for the co-applicant; overrides the process amount when set",
        ),
    ] = None
    """
    The amount a caseworker decided for the co-applicant; overrides the process amount when set
    """

    coapplicant_effective_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coapplicantEffectiveAmount"),
        pydantic.Field(
            alias="coapplicantEffectiveAmount",
            description="The amount actually used for the co-applicant (caseworker amount when set, otherwise process amount)",
        ),
    ] = None
    """
    The amount actually used for the co-applicant (caseworker amount when set, otherwise process amount)
    """

    coapplicant_amount_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="coapplicantAmountDate"),
        pydantic.Field(alias="coapplicantAmountDate", description="The date the co-applicant amount is attributed to"),
    ] = None
    """
    The date the co-applicant amount is attributed to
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
