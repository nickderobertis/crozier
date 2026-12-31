

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NormIncomeInput(UniversalBaseModel):
    """
    What a caseworker sends to add or patch an income row (identity + caseworker-writable fields only).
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

    applicant_caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="applicantCaseworkerAmount"),
        pydantic.Field(
            alias="applicantCaseworkerAmount", description="The amount the caseworker decided for the applicant"
        ),
    ] = None
    """
    The amount the caseworker decided for the applicant
    """

    applicant_amount_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="applicantAmountDate"),
        pydantic.Field(alias="applicantAmountDate", description="The date the applicant amount is attributed to"),
    ] = None
    """
    The date the applicant amount is attributed to
    """

    coapplicant_caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coapplicantCaseworkerAmount"),
        pydantic.Field(
            alias="coapplicantCaseworkerAmount", description="The amount the caseworker decided for the co-applicant"
        ),
    ] = None
    """
    The amount the caseworker decided for the co-applicant
    """

    coapplicant_amount_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="coapplicantAmountDate"),
        pydantic.Field(alias="coapplicantAmountDate", description="The date the co-applicant amount is attributed to"),
    ] = None
    """
    The date the co-applicant amount is attributed to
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
