

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .certificate_chain_certificate_chain import CertificateChainCertificateChain


class CertificateChain(UniversalBaseModel):
    certificate_chain: typing_extensions.Annotated[
        CertificateChainCertificateChain,
        FieldMetadata(alias="certificateChain"),
        pydantic.Field(alias="certificateChain", description="PEM-encoded certificate chain"),
    ]
    """
    PEM-encoded certificate chain
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
