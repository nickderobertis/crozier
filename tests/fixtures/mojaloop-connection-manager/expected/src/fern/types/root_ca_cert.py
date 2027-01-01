

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cert_info import CertInfo


class RootCaCert(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Object id
    """

    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM-encoded certificate
    """

    cert_info: typing_extensions.Annotated[
        typing.Optional[CertInfo], FieldMetadata(alias="certInfo"), pydantic.Field(alias="certInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
