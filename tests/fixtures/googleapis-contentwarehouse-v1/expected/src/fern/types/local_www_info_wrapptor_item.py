

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalWwwInfoWrapptorItem(UniversalBaseModel):
    """
    A single WrapptorItem, with a business name, an address and a phone number. We keep only the fingerprints of address and phone number. The full address and phone protos will be elsewhere within LocalWWWInfo.
    """

    addr_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addrFprint"), pydantic.Field(alias="addrFprint")
    ] = None
    biz_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bizName"), pydantic.Field(alias="bizName")
    ] = None
    phone_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="phoneFprint"), pydantic.Field(alias="phoneFprint")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
