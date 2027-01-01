

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .base_server_cert import BaseServerCert
from .cert_info import CertInfo
from .valid_invalid_state import ValidInvalidState
from .validation_list import ValidationList
from .validation_state import ValidationState


class ServerCert(BaseServerCert):
    """
    The server certificate, with info and id.
    """

    id: typing.Optional[int] = None
    root_certificate_info: typing_extensions.Annotated[
        typing.Optional[CertInfo],
        FieldMetadata(alias="rootCertificateInfo"),
        pydantic.Field(alias="rootCertificateInfo"),
    ] = None
    intermediate_chain_info: typing_extensions.Annotated[
        typing.Optional[typing.List[CertInfo]],
        FieldMetadata(alias="intermediateChainInfo"),
        pydantic.Field(alias="intermediateChainInfo", description="List of CertInfo."),
    ] = None
    """
    List of CertInfo.
    """

    server_certificate_info: typing_extensions.Annotated[
        typing.Optional[CertInfo],
        FieldMetadata(alias="serverCertificateInfo"),
        pydantic.Field(alias="serverCertificateInfo"),
    ] = None
    validations: typing.Optional[ValidationList] = None
    validation_state: typing_extensions.Annotated[
        typing.Optional[ValidationState],
        FieldMetadata(alias="validationState"),
        pydantic.Field(alias="validationState"),
    ] = None
    state: typing.Optional[ValidInvalidState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
