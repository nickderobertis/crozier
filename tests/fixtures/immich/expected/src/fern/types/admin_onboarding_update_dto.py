

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminOnboardingUpdateDto(UniversalBaseModel):
    is_onboarded: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isOnboarded"), pydantic.Field(alias="isOnboarded", description="Is admin onboarded")
    ]
    """
    Is admin onboarded
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
