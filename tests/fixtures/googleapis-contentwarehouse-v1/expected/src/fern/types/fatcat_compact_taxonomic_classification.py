

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fatcat_compact_taxonomic_classification_category import FatcatCompactTaxonomicClassificationCategory
from .fatcat_compact_taxonomic_classification_taxonomy import FatcatCompactTaxonomicClassificationTaxonomy


class FatcatCompactTaxonomicClassification(UniversalBaseModel):
    """
    A version of this proto for logging is available at cs/symbol:logged_fatcat.LoggedCompactTaxonomicClassification
    """

    category: typing.Optional[typing.List[FatcatCompactTaxonomicClassificationCategory]] = None
    classifier_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="classifierVersion"), pydantic.Field(alias="classifierVersion")
    ] = None
    taxonomy: typing.Optional[FatcatCompactTaxonomicClassificationTaxonomy] = pydantic.Field(default=None)
    """
    Either taxonomy will be set, using the enum above, or taxonomy_name will be set (if the taxonomy is not one of the ones in the enum) - never both
    """

    taxonomy_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taxonomyName"), pydantic.Field(alias="taxonomyName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
