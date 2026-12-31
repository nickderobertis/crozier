

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .funding_sources_embedded import FundingSourcesEmbedded
from .hal_link import HalLink


class FundingSources(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, HalLink]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    embedded: typing_extensions.Annotated[
        typing.Optional[FundingSourcesEmbedded], FieldMetadata(alias="_embedded"), pydantic.Field(alias="_embedded")
    ] = None
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
