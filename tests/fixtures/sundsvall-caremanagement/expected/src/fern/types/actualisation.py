

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Actualisation(UniversalBaseModel):
    """
    A Lifecare actualisation (case intake) registered on a person.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Lifecare actualisation id
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The actualisation type
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The actualisation name
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The actualisation date as Lifecare reports it
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reason for the actualisation
    """

    regards: typing.Optional[str] = pydantic.Field(default=None)
    """
    What the actualisation regards
    """

    from_who: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromWho"),
        pydantic.Field(alias="fromWho", description="Who the actualisation came from"),
    ] = None
    """
    Who the actualisation came from
    """

    caseworker: typing.Optional[str] = pydantic.Field(default=None)
    """
    The caseworker the actualisation is registered on
    """

    organization: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization the actualisation belongs to
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The actualisation status
    """

    investigation_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="investigationId"),
        pydantic.Field(alias="investigationId", description="The linked investigation id, when any"),
    ] = None
    """
    The linked investigation id, when any
    """

    service_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="serviceId"),
        pydantic.Field(alias="serviceId", description="The linked service id, when any"),
    ] = None
    """
    The linked service id, when any
    """

    decision_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="decisionId"),
        pydantic.Field(alias="decisionId", description="The linked decision id, when any"),
    ] = None
    """
    The linked decision id, when any
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
