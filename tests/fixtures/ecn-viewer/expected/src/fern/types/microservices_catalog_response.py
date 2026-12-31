

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .catalog_item_info_response import CatalogItemInfoResponse


class MicroservicesCatalogResponse(UniversalBaseModel):
    catalog_items: typing_extensions.Annotated[
        typing.Optional[typing.List[CatalogItemInfoResponse]],
        FieldMetadata(alias="catalogItems"),
        pydantic.Field(alias="catalogItems"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
