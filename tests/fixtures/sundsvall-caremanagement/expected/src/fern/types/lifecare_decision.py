

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lifecare_decision_person import LifecareDecisionPerson


class LifecareDecision(UniversalBaseModel):
    """
    A Lifecare decision, full breakdown.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Lifecare decision id
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The decision date as Lifecare reports it
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The decision type
    """

    from_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromDate"),
        pydantic.Field(alias="fromDate", description="The start date of the decision period"),
    ] = None
    """
    The start date of the decision period
    """

    to_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toDate"),
        pydantic.Field(alias="toDate", description="The end date of the decision period"),
    ] = None
    """
    The end date of the decision period
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reason for the decision
    """

    decision_maker: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="decisionMaker"),
        pydantic.Field(alias="decisionMaker", description="The decision maker"),
    ] = None
    """
    The decision maker
    """

    organization: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization the decision belongs to
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The decided amount
    """

    co_applicant: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coApplicant"),
        pydantic.Field(alias="coApplicant", description="The co-applicant the decision covers, when any"),
    ] = None
    """
    The co-applicant the decision covers, when any
    """

    reason_co_applicant: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reasonCoApplicant"),
        pydantic.Field(alias="reasonCoApplicant", description="The reason concerning the co-applicant, when any"),
    ] = None
    """
    The reason concerning the co-applicant, when any
    """

    persons: typing.Optional[typing.List[LifecareDecisionPerson]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
