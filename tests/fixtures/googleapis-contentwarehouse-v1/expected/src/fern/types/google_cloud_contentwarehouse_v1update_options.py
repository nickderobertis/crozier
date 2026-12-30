

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1merge_fields_options import GoogleCloudContentwarehouseV1MergeFieldsOptions
from .google_cloud_contentwarehouse_v1update_options_update_type import (
    GoogleCloudContentwarehouseV1UpdateOptionsUpdateType,
)


class GoogleCloudContentwarehouseV1UpdateOptions(UniversalBaseModel):
    """
    Options for Update operations.
    """

    merge_fields_options: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1MergeFieldsOptions],
        FieldMetadata(alias="mergeFieldsOptions"),
        pydantic.Field(alias="mergeFieldsOptions", description="Options for merging."),
    ] = None
    """
    Options for merging.
    """

    update_mask: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateMask"),
        pydantic.Field(
            alias="updateMask",
            description="Field mask for merging Document fields. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask",
        ),
    ] = None
    """
    Field mask for merging Document fields. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask
    """

    update_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1UpdateOptionsUpdateType],
        FieldMetadata(alias="updateType"),
        pydantic.Field(alias="updateType", description="Type for update."),
    ] = None
    """
    Type for update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
