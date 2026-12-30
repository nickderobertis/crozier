

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rules_item import PolicyRulesItem


class Policy(UniversalBaseModel):
    policy_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="policyId"), pydantic.Field(alias="policyId")
    ] = None
    interceptor_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="interceptorId"), pydantic.Field(alias="interceptorId")
    ] = None
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    rules: typing.Optional[typing.List[PolicyRulesItem]] = None
    enabled: typing.Optional[bool] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
