

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RestorePreviewSnapshot(UniversalBaseModel):
    id: typing.Optional[int] = None
    kind: typing.Optional[str] = None
    label: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    is_compatible: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
