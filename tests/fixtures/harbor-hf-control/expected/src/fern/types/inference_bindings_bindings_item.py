

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inference_bindings_bindings_item_grants_item import InferenceBindingsBindingsItemGrantsItem
from .inference_bindings_bindings_item_status import InferenceBindingsBindingsItemStatus


class InferenceBindingsBindingsItem(UniversalBaseModel):
    ref: str
    label: str
    status: InferenceBindingsBindingsItemStatus
    source_env: str
    enabled: bool
    grants: typing.List[InferenceBindingsBindingsItemGrantsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
