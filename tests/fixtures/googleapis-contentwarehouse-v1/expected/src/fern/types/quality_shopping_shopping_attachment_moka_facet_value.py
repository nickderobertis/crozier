

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityShoppingShoppingAttachmentMokaFacetValue(UniversalBaseModel):
    """
    Moka product attribute facet (go/gx).
    """

    facet_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="facetId"), pydantic.Field(alias="facetId")
    ] = None
    measure_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="measureValue"), pydantic.Field(alias="measureValue")
    ] = None
    tag_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tagId"), pydantic.Field(alias="tagId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
