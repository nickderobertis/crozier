

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LifecareCalculationIncome(UniversalBaseModel):
    """
    An income row on a Lifecare calculation.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The income type
    """

    amount_applicant: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="amountApplicant"),
        pydantic.Field(alias="amountApplicant", description="The income amount for the applicant"),
    ] = None
    """
    The income amount for the applicant
    """

    applicant_search_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicantSearchDate"),
        pydantic.Field(alias="applicantSearchDate", description="The search date Lifecare used for the applicant"),
    ] = None
    """
    The search date Lifecare used for the applicant
    """

    amount_co_applicant: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="amountCoApplicant"),
        pydantic.Field(alias="amountCoApplicant", description="The income amount for the co-applicant"),
    ] = None
    """
    The income amount for the co-applicant
    """

    co_applicant_search_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coApplicantSearchDate"),
        pydantic.Field(alias="coApplicantSearchDate", description="The search date Lifecare used for the co-applicant"),
    ] = None
    """
    The search date Lifecare used for the co-applicant
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
