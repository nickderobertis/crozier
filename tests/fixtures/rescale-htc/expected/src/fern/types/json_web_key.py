

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key import Key
from .public_key import PublicKey


class JsonWebKey(UniversalBaseModel):
    use: typing.Optional[str] = None
    key_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keyId"), pydantic.Field(alias="keyId")
    ] = None
    algorithm: typing.Optional[str] = None
    key_ops: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="keyOps"), pydantic.Field(alias="keyOps")
    ] = None
    other_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="otherParameters"),
        pydantic.Field(alias="otherParameters"),
    ] = None
    key: typing.Optional[Key] = None
    key_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keyType"), pydantic.Field(alias="keyType")
    ] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[PublicKey], FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
