

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto


class GeostoreFoodMenuItemOptionProtoIngredient(UniversalBaseModel):
    """
    This message denotes an ingredient information of a food dish.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo", description="The repeated name_info field is for the ingredient in multiple languages."
        ),
    ] = None
    """
    The repeated name_info field is for the ingredient in multiple languages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
