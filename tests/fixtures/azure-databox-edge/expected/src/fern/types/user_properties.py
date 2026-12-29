

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asymmetric_encrypted_secret import AsymmetricEncryptedSecret
from .share_access_right import ShareAccessRight


class UserProperties(UniversalBaseModel):
    """
    The user properties.
    """

    encrypted_password: typing_extensions.Annotated[
        typing.Optional[AsymmetricEncryptedSecret],
        FieldMetadata(alias="encryptedPassword"),
        pydantic.Field(alias="encryptedPassword"),
    ] = None
    share_access_rights: typing_extensions.Annotated[
        typing.Optional[typing.List[ShareAccessRight]],
        FieldMetadata(alias="shareAccessRights"),
        pydantic.Field(
            alias="shareAccessRights",
            description="List of shares that the user has rights on. This field should not be specified during user creation.",
        ),
    ] = None
    """
    List of shares that the user has rights on. This field should not be specified during user creation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
