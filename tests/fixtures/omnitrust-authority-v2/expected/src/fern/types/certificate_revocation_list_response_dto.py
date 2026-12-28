

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CertificateRevocationListResponseDto(UniversalBaseModel):
    crl_data: typing_extensions.Annotated[
        str, FieldMetadata(alias="crlData"), pydantic.Field(alias="crlData", description="Base64 encoded CRL data")
    ]
    """
    Base64 encoded CRL data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
