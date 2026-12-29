

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .webhook import Webhook


class AeInsuranceConsentBodySubscription(UniversalBaseModel):
    webhook: typing_extensions.Annotated[
        typing.Optional[Webhook], FieldMetadata(alias="Webhook"), pydantic.Field(alias="Webhook")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
