

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asymmetric_encrypted_secret import AsymmetricEncryptedSecret


class SecuritySettingsProperties(UniversalBaseModel):
    """
    The properties of security settings.
    """

    device_admin_password: typing_extensions.Annotated[
        AsymmetricEncryptedSecret,
        FieldMetadata(alias="deviceAdminPassword"),
        pydantic.Field(alias="deviceAdminPassword"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
