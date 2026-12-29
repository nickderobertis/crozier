

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document import GoogleCloudContentwarehouseV1Document
from .google_cloud_contentwarehouse_v1response_metadata import GoogleCloudContentwarehouseV1ResponseMetadata
from .google_cloud_contentwarehouse_v1rule_engine_output import GoogleCloudContentwarehouseV1RuleEngineOutput


class GoogleCloudContentwarehouseV1UpdateDocumentResponse(UniversalBaseModel):
    """
    Response message for DocumentService.UpdateDocument.
    """

    document: typing.Optional[GoogleCloudContentwarehouseV1Document] = pydantic.Field(default=None)
    """
    Updated document after executing update request.
    """

    metadata: typing.Optional[GoogleCloudContentwarehouseV1ResponseMetadata] = pydantic.Field(default=None)
    """
    Additional information for the API invocation, such as the request tracking id.
    """

    rule_engine_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RuleEngineOutput],
        FieldMetadata(alias="ruleEngineOutput"),
        pydantic.Field(
            alias="ruleEngineOutput",
            description="Output from Rule Engine recording the rule evaluator and action executor's output. Refer format in: google/cloud/contentwarehouse/v1/rule_engine.proto",
        ),
    ] = None
    """
    Output from Rule Engine recording the rule evaluator and action executor's output. Refer format in: google/cloud/contentwarehouse/v1/rule_engine.proto
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1UpdateDocumentResponse)
