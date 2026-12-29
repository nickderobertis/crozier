

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_privacy_access_access_requirements_restriction_categories_item import (
    IndexingPrivacyAccessAccessRequirementsRestrictionCategoriesItem,
)


class IndexingPrivacyAccessAccessRequirements(UniversalBaseModel):
    restriction_categories: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingPrivacyAccessAccessRequirementsRestrictionCategoriesItem]],
        FieldMetadata(alias="restrictionCategories"),
        pydantic.Field(alias="restrictionCategories"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
