

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PermissionGrantItem(UniversalBaseModel):
    action: str
    condition: str
    description: typing.Optional[str] = None
    group_id: typing.Optional[str] = None
    id: str
    inserted_at: str
    principal_uid: typing.Optional[str] = None
    resource_pattern: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
