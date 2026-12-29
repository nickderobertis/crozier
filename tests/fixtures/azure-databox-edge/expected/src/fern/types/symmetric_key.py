

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asymmetric_encrypted_secret import AsymmetricEncryptedSecret


class SymmetricKey(UniversalBaseModel):
    """
    Symmetric key for authentication.
    """

    connection_string: typing_extensions.Annotated[
        typing.Optional[AsymmetricEncryptedSecret],
        FieldMetadata(alias="connectionString"),
        pydantic.Field(alias="connectionString"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
