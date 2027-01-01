

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .common_import_fields_imported_resources import CommonImportFieldsImportedResources
from .manifest_source import ManifestSource


class CommonImportFields(UniversalBaseModel):
    source_type: typing.Optional[ManifestSource] = None
    imported_resources: typing.Optional[CommonImportFieldsImportedResources] = pydantic.Field(default=None)
    """
    An array of tree-like JSON objects or a singular tree-like JSON object representing the resources to import
    """

    large_imported_resources_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    An URL to download the imported resources when the resources are too large to be included in the response
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CommonImportFields)
