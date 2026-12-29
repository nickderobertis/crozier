

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .group_mapping import GroupMapping


class RemoteContact(UniversalBaseModel):
    contact_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contactName"), pydantic.Field(alias="contactName")
    ] = None
    last_heard_from_millis: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastHeardFromMillis"), pydantic.Field(alias="lastHeardFromMillis")
    ] = None
    endpoint: typing.Optional[str] = None
    uid: typing.Optional[str] = None
    group_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[GroupMapping]],
        FieldMetadata(alias="groupMappings"),
        pydantic.Field(alias="groupMappings"),
    ] = None
    out_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="outGroups"), pydantic.Field(alias="outGroups")
    ] = None
    in_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="inGroups"), pydantic.Field(alias="inGroups")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
