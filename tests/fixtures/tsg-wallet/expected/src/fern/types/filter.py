

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class Filter(UniversalBaseModel):
    const: typing.Optional[typing.Dict[str, typing.Any]] = None
    enum: typing.Optional[typing.List[float]] = None
    exclusive_minimum: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="exclusiveMinimum"),
        pydantic.Field(alias="exclusiveMinimum"),
    ] = None
    exclusive_maximum: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="exclusiveMaximum"),
        pydantic.Field(alias="exclusiveMaximum"),
    ] = None
    format: typing.Optional[str] = None
    min_length: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minLength"), pydantic.Field(alias="minLength")
    ] = None
    max_length: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxLength"), pydantic.Field(alias="maxLength")
    ] = None
    minimum: typing.Optional[typing.Dict[str, typing.Any]] = None
    maximum: typing.Optional[typing.Dict[str, typing.Any]] = None
    not_: typing_extensions.Annotated[
        typing.Optional["FilterItems"], FieldMetadata(alias="not"), pydantic.Field(alias="not")
    ] = None
    pattern: typing.Optional[str] = None
    contains: typing.Optional["FilterItems"] = None
    items: typing.Optional[typing.Dict[str, typing.Any]] = None
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .filter_items import FilterItems

update_forward_refs(Filter, FilterItems=FilterItems)
