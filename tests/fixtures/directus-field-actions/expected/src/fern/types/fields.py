

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Fields(UniversalBaseModel):
    id: typing.Optional[int] = None
    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique name of the collection this field is in.
    """

    field: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique name of the field. Field name is unique within the collection.
    """

    special: typing.Optional[typing.List[str]] = None
    interface: typing.Optional[str] = None
    options: typing.Optional[typing.Any] = None
    display: typing.Optional[str] = None
    display_options: typing.Optional[typing.Any] = None
    readonly: typing.Optional[bool] = None
    hidden: typing.Optional[bool] = None
    sort: typing.Optional[int] = None
    width: typing.Optional[str] = None
    translations: typing.Optional[typing.Any] = None
    note: typing.Optional[str] = None
    conditions: typing.Optional[typing.Any] = None
    required: typing.Optional[bool] = None
    group: typing.Optional["FieldsGroup"] = None
    validation: typing.Optional[typing.Any] = None
    validation_message: typing.Optional[str] = None
    searchable: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .fields_group import FieldsGroup

update_forward_refs(Fields, FieldsGroup=FieldsGroup)
