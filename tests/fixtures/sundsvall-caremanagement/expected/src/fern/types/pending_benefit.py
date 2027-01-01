

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PendingBenefit(UniversalBaseModel):
    """
    A benefit the applicant has applied for but not yet received a decision on.
    """

    benefit_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="benefitName"),
        pydantic.Field(alias="benefitName", description="Name of the pending benefit"),
    ] = None
    """
    Name of the pending benefit
    """

    applicant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicantName"),
        pydantic.Field(alias="applicantName", description="Name of the person who applied for the benefit"),
    ] = None
    """
    Name of the person who applied for the benefit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
