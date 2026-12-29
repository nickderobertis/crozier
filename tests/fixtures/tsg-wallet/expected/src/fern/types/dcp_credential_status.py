

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dcp_credential_status_status import DcpCredentialStatusStatus


class DcpCredentialStatus(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    type: str
    issuer_pid: typing_extensions.Annotated[str, FieldMetadata(alias="issuerPid"), pydantic.Field(alias="issuerPid")]
    holder_pid: typing_extensions.Annotated[str, FieldMetadata(alias="holderPid"), pydantic.Field(alias="holderPid")]
    status: DcpCredentialStatusStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
