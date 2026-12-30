

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminOverviewResponse(UniversalBaseModel):
    pending_system_requests: typing_extensions.Annotated[
        int, FieldMetadata(alias="pendingSystemRequests"), pydantic.Field(alias="pendingSystemRequests")
    ]
    unapproved_users: typing_extensions.Annotated[
        int, FieldMetadata(alias="unapprovedUsers"), pydantic.Field(alias="unapprovedUsers")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
