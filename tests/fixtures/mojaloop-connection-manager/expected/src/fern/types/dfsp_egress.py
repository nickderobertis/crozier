

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ip_entry import IpEntry


class DfspEgress(UniversalBaseModel):
    """
    DFSP Egress entity
    """

    ip_list: typing_extensions.Annotated[
        typing.Optional[typing.List[IpEntry]], FieldMetadata(alias="ipList"), pydantic.Field(alias="ipList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
