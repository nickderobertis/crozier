

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_person import LegalPerson


class LegalCitationCourtDocumentPerDocketInfo(UniversalBaseModel):
    """
    Information associated with a docket. Note that multiple dockets can be combined and argued as one and produce a single opinion
    """

    docket_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DocketID"),
        pydantic.Field(
            alias="DocketID",
            description="An alpha-numeric (usually, mostly numeric) string used to identify the case by the court",
        ),
    ] = None
    """
    An alpha-numeric (usually, mostly numeric) string used to identify the case by the court
    """

    petitioner: typing_extensions.Annotated[
        typing.Optional[typing.List[LegalPerson]],
        FieldMetadata(alias="Petitioner"),
        pydantic.Field(alias="Petitioner", description="Who is bringing the action? (X in X vs. Y)"),
    ] = None
    """
    Who is bringing the action? (X in X vs. Y)
    """

    petitioner_counsel: typing_extensions.Annotated[
        typing.Optional[typing.List[LegalPerson]],
        FieldMetadata(alias="PetitionerCounsel"),
        pydantic.Field(alias="PetitionerCounsel", description="Who represents the petitioner?"),
    ] = None
    """
    Who represents the petitioner?
    """

    respondent: typing_extensions.Annotated[
        typing.Optional[typing.List[LegalPerson]],
        FieldMetadata(alias="Respondent"),
        pydantic.Field(alias="Respondent", description="Who is responding to the action? (Y in X vs. Y)"),
    ] = None
    """
    Who is responding to the action? (Y in X vs. Y)
    """

    respondent_counsel: typing_extensions.Annotated[
        typing.Optional[typing.List[LegalPerson]],
        FieldMetadata(alias="RespondentCounsel"),
        pydantic.Field(alias="RespondentCounsel", description="Who represents the respondent?"),
    ] = None
    """
    Who represents the respondent?
    """

    topic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Topic"),
        pydantic.Field(alias="Topic", description='The "in re" or "matter of" field.'),
    ] = None
    """
    The "in re" or "matter of" field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
