

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .acceptable_usage_dto import AcceptableUsageDto
from .contact_dto import ContactDto


class TechnicalAssuranceDto(UniversalBaseModel):
    acceptable_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[AcceptableUsageDto]],
        FieldMetadata(alias="AcceptableUsage"),
        pydantic.Field(
            alias="AcceptableUsage",
            description='Describes the workflows and/or personas that the technical assurance value is valid for (e.g., This data has a technical assurance property of "trusted" and it is suitable for Seismic Interpretation).',
        ),
    ] = None
    """
    Describes the workflows and/or personas that the technical assurance value is valid for (e.g., This data has a technical assurance property of "trusted" and it is suitable for Seismic Interpretation).
    """

    comment: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Comment"),
        pydantic.Field(
            alias="Comment", description="Any additional context to support the determination of technical assurance"
        ),
    ] = None
    """
    Any additional context to support the determination of technical assurance
    """

    effective_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="EffectiveDate"),
        pydantic.Field(
            alias="EffectiveDate",
            description="Date when the technical assurance determination for this record has taken place",
        ),
    ] = None
    """
    Date when the technical assurance determination for this record has taken place
    """

    reviewers: typing_extensions.Annotated[
        typing.Optional[typing.List[ContactDto]],
        FieldMetadata(alias="Reviewers"),
        pydantic.Field(
            alias="Reviewers",
            description="The individuals, or roles, that reviewed and determined the technical assurance value",
        ),
    ] = None
    """
    The individuals, or roles, that reviewed and determined the technical assurance value
    """

    technical_assurance_type_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="TechnicalAssuranceTypeID"),
        pydantic.Field(
            alias="TechnicalAssuranceTypeID",
            description='Describes a master-data record\'s overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.',
        ),
    ]
    """
    Describes a master-data record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single "preferred" or "definitive" record by comparison with other records.
    """

    unacceptable_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[AcceptableUsageDto]],
        FieldMetadata(alias="UnacceptableUsage"),
        pydantic.Field(
            alias="UnacceptableUsage",
            description='Describes the workflows and/or personas that the technical assurance value is not valid for (e.g., This data has a technical assurance property of "trusted", but it is not suitable for Seismic Interpretation).',
        ),
    ] = None
    """
    Describes the workflows and/or personas that the technical assurance value is not valid for (e.g., This data has a technical assurance property of "trusted", but it is not suitable for Seismic Interpretation).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
