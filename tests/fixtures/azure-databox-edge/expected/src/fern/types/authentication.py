

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .symmetric_key import SymmetricKey


class Authentication(UniversalBaseModel):
    """
    Authentication mechanism for IoT devices.
    """

    symmetric_key: typing_extensions.Annotated[
        typing.Optional[SymmetricKey], FieldMetadata(alias="symmetricKey"), pydantic.Field(alias="symmetricKey")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
