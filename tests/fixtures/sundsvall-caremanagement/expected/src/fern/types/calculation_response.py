

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CalculationResponse(UniversalBaseModel):
    """
    The created Lifecare calculation id plus the income warnings to review.
    """

    calculation_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="calculationId"),
        pydantic.Field(alias="calculationId", description="The id of the calculation created in Lifecare FamilyCare"),
    ] = None
    """
    The id of the calculation created in Lifecare FamilyCare
    """

    unhandled_incomes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="unhandledIncomes"),
        pydantic.Field(
            alias="unhandledIncomes",
            description="SSBTEK incomes that could not be auto-transferred and must be reviewed",
        ),
    ] = None
    """
    SSBTEK incomes that could not be auto-transferred and must be reviewed
    """

    change_warnings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="changeWarnings"),
        pydantic.Field(
            alias="changeWarnings",
            description="Benefits whose net income changed beyond the threshold between the periods",
        ),
    ] = None
    """
    Benefits whose net income changed beyond the threshold between the periods
    """

    information_complete: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="informationComplete"),
        pydantic.Field(
            alias="informationComplete",
            description="Whether this month's calculation covers every income type the previous month's did — false means SSBTEK data is still missing and the process should poll again",
        ),
    ] = None
    """
    Whether this month's calculation covers every income type the previous month's did — false means SSBTEK data is still missing and the process should poll again
    """

    missing_income_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="missingIncomeTypes"),
        pydantic.Field(
            alias="missingIncomeTypes",
            description="Previous-month income types not yet present this month (the SSBTEK data still being awaited)",
        ),
    ] = None
    """
    Previous-month income types not yet present this month (the SSBTEK data still being awaited)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
