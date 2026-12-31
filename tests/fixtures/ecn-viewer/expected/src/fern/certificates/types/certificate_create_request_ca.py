

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .certificate_create_request_ca_type import CertificateCreateRequestCaType


class CertificateCreateRequestCa(UniversalBaseModel):
    type: typing.Optional[CertificateCreateRequestCaType] = pydantic.Field(default=None)
    """
    Type of CA
    """

    secret_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secretName"),
        pydantic.Field(alias="secretName", description="Name of the CA secret"),
    ] = None
    """
    Name of the CA secret
    """

    cert: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded certificate (for direct type)
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded private key (for direct type)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
