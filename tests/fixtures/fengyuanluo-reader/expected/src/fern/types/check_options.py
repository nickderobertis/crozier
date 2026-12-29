

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CheckOptions(UniversalBaseModel):
    keyword: typing.Optional[str] = None
    timeout_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="timeoutMs"), pydantic.Field(alias="timeoutMs")
    ] = None
    check_search: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checkSearch"), pydantic.Field(alias="checkSearch")
    ] = None
    check_discovery: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checkDiscovery"), pydantic.Field(alias="checkDiscovery")
    ] = None
    check_info: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checkInfo"), pydantic.Field(alias="checkInfo")
    ] = None
    check_toc: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checkToc"), pydantic.Field(alias="checkToc")
    ] = None
    check_content: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checkContent"), pydantic.Field(alias="checkContent")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
