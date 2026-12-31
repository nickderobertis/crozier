

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .allow_list_rules import AllowListRules
from .allow_list_states import AllowListStates


class AllowListEntry(UniversalBaseModel):
    cidr_block: typing_extensions.Annotated[str, FieldMetadata(alias="cidrBlock"), pydantic.Field(alias="cidrBlock")]
    rule_type: typing_extensions.Annotated[
        AllowListRules, FieldMetadata(alias="ruleType"), pydantic.Field(alias="ruleType")
    ]
    duration: typing.Optional[str] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    comment: typing.Optional[str] = None
    state: typing.Optional[AllowListStates] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
