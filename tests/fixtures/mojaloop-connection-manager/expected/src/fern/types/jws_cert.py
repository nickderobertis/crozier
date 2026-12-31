

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .base_jws_cert import BaseJwsCert
from .validation_list import ValidationList
from .validation_state import ValidationState


class JwsCert(BaseJwsCert):
    """
    The JWS public key, with info and id.
    """

    validations: typing.Optional[ValidationList] = None
    validation_state: typing_extensions.Annotated[
        typing.Optional[ValidationState],
        FieldMetadata(alias="validationState"),
        pydantic.Field(alias="validationState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
