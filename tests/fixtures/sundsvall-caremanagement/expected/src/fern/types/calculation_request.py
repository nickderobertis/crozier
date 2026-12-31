

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CalculationRequest(UniversalBaseModel):
    """
    Request to build and post the SSBTEK-driven calculation for an application month.
    """

    applicant: str = pydantic.Field()
    """
    The applicant's partyId (personId GUID)
    """

    co_applicant: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coApplicant"),
        pydantic.Field(
            alias="coApplicant",
            description="The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner",
        ),
    ] = None
    """
    The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner
    """

    application_month: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="applicationMonth"),
        pydantic.Field(alias="applicationMonth", description="The application month (ISO year-month, yyyy-MM)"),
    ]
    """
    The application month (ISO year-month, yyyy-MM)
    """

    errand_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="errandId"),
        pydantic.Field(
            alias="errandId",
            description="The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.",
        ),
    ]
    """
    The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.
    """

    classified_incomes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="classifiedIncomes"),
        pydantic.Field(
            alias="classifiedIncomes",
            description="The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.",
        ),
    ] = None
    """
    The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.
    """

    unhandled_incomes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="unhandledIncomes"),
        pydantic.Field(
            alias="unhandledIncomes",
            description="The unhandled-income warnings from the operaton rules, recorded on the errand recommendation",
        ),
    ] = None
    """
    The unhandled-income warnings from the operaton rules, recorded on the errand recommendation
    """

    change_warnings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="changeWarnings"),
        pydantic.Field(
            alias="changeWarnings",
            description="The period-over-period change warnings from the operaton rules, recorded on the errand recommendation",
        ),
    ] = None
    """
    The period-over-period change warnings from the operaton rules, recorded on the errand recommendation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
