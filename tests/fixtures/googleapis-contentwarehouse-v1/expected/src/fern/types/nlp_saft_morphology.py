

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_morphology_attr_value_item import NlpSaftMorphologyAttrValueItem


class NlpSaftMorphology(UniversalBaseModel):
    """
    Message that stores information about the morphology of a token.
    """

    attr_value: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSaftMorphologyAttrValueItem]],
        FieldMetadata(alias="attrValue"),
        pydantic.Field(alias="attrValue", description="A list of morphology attribute-value pairs."),
    ] = None
    """
    A list of morphology attribute-value pairs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
