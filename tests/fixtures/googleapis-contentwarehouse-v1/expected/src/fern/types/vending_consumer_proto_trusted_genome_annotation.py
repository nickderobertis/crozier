

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vending_consumer_proto_trusted_genome_annotation_test_code_item import (
    VendingConsumerProtoTrustedGenomeAnnotationTestCodeItem,
)
from .vending_consumer_proto_trusted_genome_hierarchy import VendingConsumerProtoTrustedGenomeHierarchy
from .vending_consumer_proto_trusted_genome_policy import VendingConsumerProtoTrustedGenomePolicy


class VendingConsumerProtoTrustedGenomeAnnotation(UniversalBaseModel):
    """
    ------------------------------------------------------------------------------ Proto message containing the trusted genome entities that belong to an app. Document type: ANDROID_APP See go/gd-server-design for more info. ## Next tag: 4
    """

    policy: typing.Optional[VendingConsumerProtoTrustedGenomePolicy] = pydantic.Field(default=None)
    """
    The list of trusted genome policy.
    """

    test_code: typing_extensions.Annotated[
        typing.Optional[typing.List[VendingConsumerProtoTrustedGenomeAnnotationTestCodeItem]],
        FieldMetadata(alias="testCode"),
        pydantic.Field(
            alias="testCode",
            description="The list of test code, used to log when serving. The test code is set in both control and experiment annotations when they are different.",
        ),
    ] = None
    """
    The list of test code, used to log when serving. The test code is set in both control and experiment annotations when they are different.
    """

    trusted_genome_hierarchy: typing_extensions.Annotated[
        typing.Optional[typing.List[VendingConsumerProtoTrustedGenomeHierarchy]],
        FieldMetadata(alias="trustedGenomeHierarchy"),
        pydantic.Field(
            alias="trustedGenomeHierarchy",
            description="The list of trusted genome hierarchy. One trusted_genome_hierarchy may contain one or multiple entities. This is required for TG 2.0 tags.",
        ),
    ] = None
    """
    The list of trusted genome hierarchy. One trusted_genome_hierarchy may contain one or multiple entities. This is required for TG 2.0 tags.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
