

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_sign_in_method_method import AssistantApiSignInMethodMethod


class AssistantApiSignInMethod(UniversalBaseModel):
    """
    The method of sign in which the client supports.
    """

    method: typing.Optional[AssistantApiSignInMethodMethod] = None
    sign_in_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="signInRequired"),
        pydantic.Field(
            alias="signInRequired",
            description="Make Google sign-in mandatory for using Google Assistant on the device.",
        ),
    ] = None
    """
    Make Google sign-in mandatory for using Google Assistant on the device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
