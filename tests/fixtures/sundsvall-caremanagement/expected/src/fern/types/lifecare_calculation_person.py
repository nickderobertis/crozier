

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LifecareCalculationPerson(UniversalBaseModel):
    """
    A household member on a Lifecare calculation.
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personId"),
        pydantic.Field(alias="personId", description="The Lifecare person id"),
    ] = None
    """
    The Lifecare person id
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The person name
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount the person contributes to the norm
    """

    deviation_from_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviationFromDate"),
        pydantic.Field(alias="deviationFromDate", description="The start date of the deviation period, when any"),
    ] = None
    """
    The start date of the deviation period, when any
    """

    deviation_to_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviationToDate"),
        pydantic.Field(alias="deviationToDate", description="The end date of the deviation period, when any"),
    ] = None
    """
    The end date of the deviation period, when any
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
