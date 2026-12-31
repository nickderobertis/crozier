

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId


class BulkInstallTargetInput(UniversalBaseModel):
    destination_org_id: str
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    destination_auth_token: str = pydantic.Field()
    """
    Write-only org-scoped token for the destination org. Never persisted or returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
