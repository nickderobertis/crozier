

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata_model_field_requirement import MetadataModelFieldRequirement


class PatchedMetaDataModelField(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    field: typing.Optional[int] = None
    content_type: typing.Optional[int] = None
    is_required_for: typing.Optional[typing.List[MetadataModelFieldRequirement]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
