

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_product_metadata_product_source import (
    AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource,
)


class AppsPeopleOzExternalMergedpeopleapiProductMetadata(UniversalBaseModel):
    product_source: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource],
        FieldMetadata(alias="productSource"),
        pydantic.Field(alias="productSource"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
