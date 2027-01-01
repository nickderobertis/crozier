

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .signed_message_algorithm import SignedMessageAlgorithm
from .signed_message_signature import SignedMessageSignature


class SignedMessage(UniversalBaseModel):
    """
    A list of signed messages returned for raw signing.
    """

    content: typing.Optional[str] = None
    algorithm: typing.Optional[SignedMessageAlgorithm] = None
    derivation_path: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="derivationPath"),
        pydantic.Field(alias="derivationPath"),
    ] = None
    signature: typing.Optional[SignedMessageSignature] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
