

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_condition import ThrottleCondition


class JwtClaimsCondition(ThrottleCondition):
    attribute: str
    claim_url: typing_extensions.Annotated[str, FieldMetadata(alias="claimUrl"), pydantic.Field(alias="claimUrl")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
