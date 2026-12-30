

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RestorePreviewResource(UniversalBaseModel):
    type: typing.Optional[str] = None
    id: typing.Optional[int] = None
    exists_in_live: typing.Optional[bool] = None
    exists_in_snapshot: typing.Optional[bool] = None
    file_on_disk: typing.Optional[bool] = None
    changed_fields: typing.Optional[typing.Any] = None
    dependent_counts: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
