

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1access_control_action import GoogleCloudContentwarehouseV1AccessControlAction
from .google_cloud_contentwarehouse_v1add_to_folder_action import GoogleCloudContentwarehouseV1AddToFolderAction
from .google_cloud_contentwarehouse_v1data_update_action import GoogleCloudContentwarehouseV1DataUpdateAction
from .google_cloud_contentwarehouse_v1data_validation_action import GoogleCloudContentwarehouseV1DataValidationAction
from .google_cloud_contentwarehouse_v1delete_document_action import GoogleCloudContentwarehouseV1DeleteDocumentAction
from .google_cloud_contentwarehouse_v1publish_action import GoogleCloudContentwarehouseV1PublishAction
from .google_cloud_contentwarehouse_v1remove_from_folder_action import (
    GoogleCloudContentwarehouseV1RemoveFromFolderAction,
)


class GoogleCloudContentwarehouseV1Action(UniversalBaseModel):
    """
    Represents the action triggered by Rule Engine when the rule is true.
    """

    access_control: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1AccessControlAction],
        FieldMetadata(alias="accessControl"),
        pydantic.Field(alias="accessControl", description="Action triggering access control operations."),
    ] = None
    """
    Action triggering access control operations.
    """

    action_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="actionId"),
        pydantic.Field(alias="actionId", description="ID of the action. Managed internally."),
    ] = None
    """
    ID of the action. Managed internally.
    """

    add_to_folder: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1AddToFolderAction],
        FieldMetadata(alias="addToFolder"),
        pydantic.Field(alias="addToFolder", description="Action triggering create document link operation."),
    ] = None
    """
    Action triggering create document link operation.
    """

    data_update: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DataUpdateAction],
        FieldMetadata(alias="dataUpdate"),
        pydantic.Field(alias="dataUpdate", description="Action triggering data update operations."),
    ] = None
    """
    Action triggering data update operations.
    """

    data_validation: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DataValidationAction],
        FieldMetadata(alias="dataValidation"),
        pydantic.Field(alias="dataValidation", description="Action triggering data validation operations."),
    ] = None
    """
    Action triggering data validation operations.
    """

    delete_document_action: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DeleteDocumentAction],
        FieldMetadata(alias="deleteDocumentAction"),
        pydantic.Field(alias="deleteDocumentAction", description="Action deleting the document."),
    ] = None
    """
    Action deleting the document.
    """

    publish_to_pub_sub: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1PublishAction],
        FieldMetadata(alias="publishToPubSub"),
        pydantic.Field(alias="publishToPubSub", description="Action publish to Pub/Sub operation."),
    ] = None
    """
    Action publish to Pub/Sub operation.
    """

    remove_from_folder_action: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RemoveFromFolderAction],
        FieldMetadata(alias="removeFromFolderAction"),
        pydantic.Field(alias="removeFromFolderAction", description="Action removing a document from a folder."),
    ] = None
    """
    Action removing a document from a folder.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
