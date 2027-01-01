

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_manifest_request_metadata_markdown import ExportManifestRequestMetadataMarkdown


class ExportManifestRequestMetadata(UniversalBaseModel):
    markdown: typing.Optional[ExportManifestRequestMetadataMarkdown] = None
    docs_link: typing.Optional[str] = None
    source_blueprint_name: typing.Optional[str] = None
    source_blueprint_slug: typing.Optional[str] = None
    source_blueprint_version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
