

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .protection_level import ProtectionLevel


class SecretAttributeContentData(UniversalBaseModel):
    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    Secret attribute data
    """

    protection_level: typing_extensions.Annotated[
        typing.Optional[ProtectionLevel],
        FieldMetadata(alias="protectionLevel"),
        pydantic.Field(alias="protectionLevel", description="Level of protection of the data"),
    ] = None
    """
    Level of protection of the data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
