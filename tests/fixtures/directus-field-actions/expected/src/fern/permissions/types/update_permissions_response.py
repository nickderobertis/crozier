

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.permissions import Permissions
from ...types.x_metadata import XMetadata


class UpdatePermissionsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[Permissions]] = None
    meta: typing.Optional[XMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
