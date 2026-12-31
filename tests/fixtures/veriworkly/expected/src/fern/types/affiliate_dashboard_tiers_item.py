

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AffiliateDashboardTiersItem(UniversalBaseModel):
    key: typing.Optional[str] = None
    name: typing.Optional[str] = None
    rate_bps: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="rateBps"), pydantic.Field(alias="rateBps")
    ] = None
    required_conversions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="requiredConversions"), pydantic.Field(alias="requiredConversions")
    ] = None
    perks: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
