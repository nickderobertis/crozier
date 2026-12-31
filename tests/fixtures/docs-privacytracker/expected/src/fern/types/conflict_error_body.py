

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .conflict_error_body_code import ConflictErrorBodyCode
from .error import Error


class ConflictErrorBody(Error):
    code: typing.Optional[ConflictErrorBodyCode] = None
    signature_present: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="signaturePresent"),
        pydantic.Field(alias="signaturePresent", description="False when the bundle carried no signature at all."),
    ] = None
    """
    False when the bundle carried no signature at all.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
