

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LifecareDecisionPerson(UniversalBaseModel):
    """
    A person on a Lifecare decision.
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

    co_applicant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="coApplicant"),
        pydantic.Field(alias="coApplicant", description="Whether the person is the co-applicant"),
    ] = None
    """
    Whether the person is the co-applicant
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
