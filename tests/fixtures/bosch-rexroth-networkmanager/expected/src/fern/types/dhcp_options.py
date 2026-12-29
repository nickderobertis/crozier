

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dhcp_identifiers import DhcpIdentifiers


class DhcpOptions(UniversalBaseModel):
    dhcp_identifier: typing_extensions.Annotated[
        typing.Optional[DhcpIdentifiers], FieldMetadata(alias="dhcpIdentifier"), pydantic.Field(alias="dhcpIdentifier")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
