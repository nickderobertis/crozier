

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_converted_resume import AtsConvertedResume


class AtsConvertResumeResponseData(UniversalBaseModel):
    resume: typing.Optional[AtsConvertedResume] = None
    credits_spent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="creditsSpent"),
        pydantic.Field(
            alias="creditsSpent",
            description="Requires an active AI Credits or Bundle entitlement — this endpoint spends credits independently of the shared ATS scan quota above.",
        ),
    ] = None
    """
    Requires an active AI Credits or Bundle entitlement — this endpoint spends credits independently of the shared ATS scan quota above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
