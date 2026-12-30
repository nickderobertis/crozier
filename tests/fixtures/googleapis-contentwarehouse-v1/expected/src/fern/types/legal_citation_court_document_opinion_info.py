

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_person import LegalPerson


class LegalCitationCourtDocumentOpinionInfo(UniversalBaseModel):
    """
    A variety of opinions may be published as a single document. We have one OpinionInfo for each opinion About the "CONCURRING" opinion type: It means that a judge "concurs" to the conclusion (judegment) of the majority of the court, however, he may not agree with the argument in the primary opinion. If multiple judges "concur" or "dissent" the primary opinion, then one judge delivers their opinion, and other judges are said to "join" him.
    """

    bench: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Bench"), pydantic.Field(alias="Bench")
    ] = None
    delivered_by: typing_extensions.Annotated[
        typing.Optional[LegalPerson],
        FieldMetadata(alias="DeliveredBy"),
        pydantic.Field(
            alias="DeliveredBy",
            description="if Type == PER_CURIAM, then DeliveredBy is unnecessary since it is delivered by the full court. Who delivered the opinion?",
        ),
    ] = None
    """
    if Type == PER_CURIAM, then DeliveredBy is unnecessary since it is delivered by the full court. Who delivered the opinion?
    """

    joined_by: typing_extensions.Annotated[
        typing.Optional[LegalPerson],
        FieldMetadata(alias="JoinedBy"),
        pydantic.Field(alias="JoinedBy", description="Who agrees with the opinion"),
    ] = None
    """
    Who agrees with the opinion
    """

    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type", description="OpinionType")
    ] = None
    """
    OpinionType
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
