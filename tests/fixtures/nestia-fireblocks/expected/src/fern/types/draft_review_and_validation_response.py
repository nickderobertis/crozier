

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .draft_response import DraftResponse
from .policy_validation import PolicyValidation


class DraftReviewAndValidationResponse(UniversalBaseModel):
    """
    Draft validation
    """

    draft_response: typing_extensions.Annotated[
        DraftResponse, FieldMetadata(alias="draftResponse"), pydantic.Field(alias="draftResponse")
    ]
    validation: PolicyValidation

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
