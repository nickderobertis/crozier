

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base_server_cert_intermediate_chain import BaseServerCertIntermediateChain


class BaseServerCert(UniversalBaseModel):
    """
    The server certificate.
    """

    root_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rootCertificate"),
        pydantic.Field(alias="rootCertificate", description="PEM-encoded root CA certificate"),
    ] = None
    """
    PEM-encoded root CA certificate
    """

    intermediate_chain: typing_extensions.Annotated[
        typing.Optional[BaseServerCertIntermediateChain],
        FieldMetadata(alias="intermediateChain"),
        pydantic.Field(
            alias="intermediateChain",
            description="PEM-encoded intermediate chain certificates (string or array of strings)",
        ),
    ] = None
    """
    PEM-encoded intermediate chain certificates (string or array of strings)
    """

    server_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverCertificate"),
        pydantic.Field(alias="serverCertificate", description="PEM-encoded server certificate"),
    ] = None
    """
    PEM-encoded server certificate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
