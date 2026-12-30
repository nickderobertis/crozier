

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class LocalWwwInfoAddress(UniversalBaseModel):
    """
    These are the addresses, phone numbers, and opening hours related to this document, or the local businesses mentioned on this document. We currently populate these fields from web extractions, i.e, from the data present explicitly on the document, but in future, they can also be filled with data coming from the local index. We populate addresses and phone numbers only if there are <= 4 addresses and phone numbers on the document, respectively. This is primarily for space reasons.
    """

    addr_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addrFprint"), pydantic.Field(alias="addrFprint")
    ] = None
    address: typing.Optional["GeostoreAddressProto"] = None
    lat_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="latE7"), pydantic.Field(alias="latE7")
    ] = None
    lng_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lngE7"), pydantic.Field(alias="lngE7")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geostore_address_proto import GeostoreAddressProto

update_forward_refs(LocalWwwInfoAddress, GeostoreAddressProto=GeostoreAddressProto)
