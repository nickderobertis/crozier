

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_tiers_item_monetization_attributes import ApiTiersItemMonetizationAttributes


class ApiTiersItem(UniversalBaseModel):
    tier_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tierName"), pydantic.Field(alias="tierName")
    ] = None
    tier_plan: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tierPlan"), pydantic.Field(alias="tierPlan")
    ] = None
    monetization_attributes: typing_extensions.Annotated[
        typing.Optional[ApiTiersItemMonetizationAttributes],
        FieldMetadata(alias="monetizationAttributes"),
        pydantic.Field(alias="monetizationAttributes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
