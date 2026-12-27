

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_store_type import KeyStoreType


class KeyStoreSecretContent(UniversalBaseModel):
    """
    Secret representing Key Store
    """

    key_store_type: typing_extensions.Annotated[
        KeyStoreType,
        FieldMetadata(alias="keyStoreType"),
        pydantic.Field(alias="keyStoreType", description="Key Store type"),
    ]
    """
    Key Store type
    """

    content: str = pydantic.Field()
    """
    BASE64 encoded content of key store
    """

    password: str = pydantic.Field()
    """
    Password for key store
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
