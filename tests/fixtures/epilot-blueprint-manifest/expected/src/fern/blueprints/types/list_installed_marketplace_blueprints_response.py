

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.installed_marketplace_blueprint_item import InstalledMarketplaceBlueprintItem


class ListInstalledMarketplaceBlueprintsResponse(UniversalBaseModel):
    total: typing.Optional[int] = None
    results: typing.Optional[typing.List[InstalledMarketplaceBlueprintItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
