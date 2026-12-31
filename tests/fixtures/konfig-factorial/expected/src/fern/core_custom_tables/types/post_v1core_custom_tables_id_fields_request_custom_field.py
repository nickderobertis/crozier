

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_v1core_custom_tables_id_fields_request_custom_field_choice_options import (
    PostV1CoreCustomTablesIdFieldsRequestCustomFieldChoiceOptions,
)


class PostV1CoreCustomTablesIdFieldsRequestCustomField(UniversalBaseModel):
    id: typing.Optional[int] = None
    label: typing.Optional[str] = None
    identifier: typing.Optional[str] = None
    position: typing.Optional[int] = None
    required: typing.Optional[bool] = None
    field_type: typing.Optional[str] = None
    min_value: typing.Optional[int] = None
    max_value: typing.Optional[int] = None
    slug_id: typing.Optional[int] = None
    slug_name: typing.Optional[str] = None
    choice_options: typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomFieldChoiceOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
