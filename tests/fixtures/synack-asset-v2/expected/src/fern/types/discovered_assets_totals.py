

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DiscoveredAssetsTotals(UniversalBaseModel):
    all_: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="all"), pydantic.Field(alias="all")
    ] = None
    unconfirmed: typing.Optional[float] = None
    in_triage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="inTriage"), pydantic.Field(alias="inTriage")
    ] = None
    triaged: typing.Optional[float] = None
    confirmed: typing.Optional[float] = None
    rejected: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
