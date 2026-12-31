

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .verification_policy import VerificationPolicy


class VerificationPolicyPage(UniversalBaseModel):
    self_: typing_extensions.Annotated[str, FieldMetadata(alias="self"), pydantic.Field(alias="self")]
    kind: str
    page_of: typing_extensions.Annotated[str, FieldMetadata(alias="pageOf"), pydantic.Field(alias="pageOf")]
    next: typing.Optional[str] = None
    previous: typing.Optional[str] = None
    contents: typing.Optional[typing.List[VerificationPolicy]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
