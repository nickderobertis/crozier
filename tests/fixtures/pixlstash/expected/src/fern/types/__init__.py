



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .apply_scores_response import ApplyScoresResponse
    from .bulk_picture_tags_response import BulkPictureTagsResponse
    from .character_delete_response import CharacterDeleteResponse
    from .character_face_assignment_response import CharacterFaceAssignmentResponse
    from .character_likeness_result_response import CharacterLikenessResultResponse
    from .character_list_item_response import CharacterListItemResponse
    from .character_membership_response import CharacterMembershipResponse
    from .character_mutation_response import CharacterMutationResponse
    from .character_reference_pictures_response import CharacterReferencePicturesResponse
    from .character_response import CharacterResponse
    from .character_summary_response import CharacterSummaryResponse
    from .export_start_response import ExportStartResponse
    from .export_status_response import ExportStatusResponse
    from .face_likeness_match_response import FaceLikenessMatchResponse
    from .grid_picture import GridPicture
    from .hash_compare_response import HashCompareResponse
    from .http_validation_error import HttpValidationError
    from .image_likeness_match_response import ImageLikenessMatchResponse
    from .import_result_entry import ImportResultEntry
    from .import_start_response import ImportStartResponse
    from .import_status_response import ImportStatusResponse
    from .list_picture_tags_response import ListPictureTagsResponse
    from .message_response import MessageResponse
    from .picture_count_response import PictureCountResponse
    from .picture_delete_response import PictureDeleteResponse
    from .picture_full_metadata_response import PictureFullMetadataResponse
    from .picture_metadata_response import PictureMetadataResponse
    from .picture_patch_response import PicturePatchResponse
    from .picture_set_add_picture_response import PictureSetAddPictureResponse
    from .picture_set_bulk_add_response import PictureSetBulkAddResponse
    from .picture_set_bulk_replace_response import PictureSetBulkReplaceResponse
    from .picture_set_create_response import PictureSetCreateResponse
    from .picture_set_delete_response import PictureSetDeleteResponse
    from .picture_set_members_response import PictureSetMembersResponse
    from .picture_set_pictures_response import PictureSetPicturesResponse
    from .picture_set_remove_picture_response import PictureSetRemovePictureResponse
    from .picture_set_response import PictureSetResponse
    from .picture_set_update_response import PictureSetUpdateResponse
    from .picture_tags_response import PictureTagsResponse
    from .project_attachment_response import ProjectAttachmentResponse
    from .project_delete_response import ProjectDeleteResponse
    from .project_membership_response import ProjectMembershipResponse
    from .project_picture_set_response import ProjectPictureSetResponse
    from .project_response import ProjectResponse
    from .project_summary_response import ProjectSummaryResponse
    from .registration_status_response import RegistrationStatusResponse
    from .restore_preview_resource import RestorePreviewResource
    from .restore_preview_response import RestorePreviewResponse
    from .restore_preview_snapshot import RestorePreviewSnapshot
    from .restore_report_response import RestoreReportResponse
    from .scrapheap_delete_response import ScrapheapDeleteResponse
    from .scrapheap_restore_response import ScrapheapRestoreResponse
    from .session_status_response import SessionStatusResponse
    from .set_project_for_pictures_response import SetProjectForPicturesResponse
    from .snapshot_response import SnapshotResponse
    from .snapshots_status_response import SnapshotsStatusResponse
    from .sort_mechanism_response import SortMechanismResponse
    from .stack_order_response import StackOrderResponse
    from .stack_response import StackResponse
    from .stream_pictures_response import StreamPicturesResponse
    from .tag_count_response import TagCountResponse
    from .tag_item_response import TagItemResponse
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .version_response import VersionResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ApplyScoresResponse": ".apply_scores_response",
    "BulkPictureTagsResponse": ".bulk_picture_tags_response",
    "CharacterDeleteResponse": ".character_delete_response",
    "CharacterFaceAssignmentResponse": ".character_face_assignment_response",
    "CharacterLikenessResultResponse": ".character_likeness_result_response",
    "CharacterListItemResponse": ".character_list_item_response",
    "CharacterMembershipResponse": ".character_membership_response",
    "CharacterMutationResponse": ".character_mutation_response",
    "CharacterReferencePicturesResponse": ".character_reference_pictures_response",
    "CharacterResponse": ".character_response",
    "CharacterSummaryResponse": ".character_summary_response",
    "ExportStartResponse": ".export_start_response",
    "ExportStatusResponse": ".export_status_response",
    "FaceLikenessMatchResponse": ".face_likeness_match_response",
    "GridPicture": ".grid_picture",
    "HashCompareResponse": ".hash_compare_response",
    "HttpValidationError": ".http_validation_error",
    "ImageLikenessMatchResponse": ".image_likeness_match_response",
    "ImportResultEntry": ".import_result_entry",
    "ImportStartResponse": ".import_start_response",
    "ImportStatusResponse": ".import_status_response",
    "ListPictureTagsResponse": ".list_picture_tags_response",
    "MessageResponse": ".message_response",
    "PictureCountResponse": ".picture_count_response",
    "PictureDeleteResponse": ".picture_delete_response",
    "PictureFullMetadataResponse": ".picture_full_metadata_response",
    "PictureMetadataResponse": ".picture_metadata_response",
    "PicturePatchResponse": ".picture_patch_response",
    "PictureSetAddPictureResponse": ".picture_set_add_picture_response",
    "PictureSetBulkAddResponse": ".picture_set_bulk_add_response",
    "PictureSetBulkReplaceResponse": ".picture_set_bulk_replace_response",
    "PictureSetCreateResponse": ".picture_set_create_response",
    "PictureSetDeleteResponse": ".picture_set_delete_response",
    "PictureSetMembersResponse": ".picture_set_members_response",
    "PictureSetPicturesResponse": ".picture_set_pictures_response",
    "PictureSetRemovePictureResponse": ".picture_set_remove_picture_response",
    "PictureSetResponse": ".picture_set_response",
    "PictureSetUpdateResponse": ".picture_set_update_response",
    "PictureTagsResponse": ".picture_tags_response",
    "ProjectAttachmentResponse": ".project_attachment_response",
    "ProjectDeleteResponse": ".project_delete_response",
    "ProjectMembershipResponse": ".project_membership_response",
    "ProjectPictureSetResponse": ".project_picture_set_response",
    "ProjectResponse": ".project_response",
    "ProjectSummaryResponse": ".project_summary_response",
    "RegistrationStatusResponse": ".registration_status_response",
    "RestorePreviewResource": ".restore_preview_resource",
    "RestorePreviewResponse": ".restore_preview_response",
    "RestorePreviewSnapshot": ".restore_preview_snapshot",
    "RestoreReportResponse": ".restore_report_response",
    "ScrapheapDeleteResponse": ".scrapheap_delete_response",
    "ScrapheapRestoreResponse": ".scrapheap_restore_response",
    "SessionStatusResponse": ".session_status_response",
    "SetProjectForPicturesResponse": ".set_project_for_pictures_response",
    "SnapshotResponse": ".snapshot_response",
    "SnapshotsStatusResponse": ".snapshots_status_response",
    "SortMechanismResponse": ".sort_mechanism_response",
    "StackOrderResponse": ".stack_order_response",
    "StackResponse": ".stack_response",
    "StreamPicturesResponse": ".stream_pictures_response",
    "TagCountResponse": ".tag_count_response",
    "TagItemResponse": ".tag_item_response",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VersionResponse": ".version_response",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ApplyScoresResponse",
    "BulkPictureTagsResponse",
    "CharacterDeleteResponse",
    "CharacterFaceAssignmentResponse",
    "CharacterLikenessResultResponse",
    "CharacterListItemResponse",
    "CharacterMembershipResponse",
    "CharacterMutationResponse",
    "CharacterReferencePicturesResponse",
    "CharacterResponse",
    "CharacterSummaryResponse",
    "ExportStartResponse",
    "ExportStatusResponse",
    "FaceLikenessMatchResponse",
    "GridPicture",
    "HashCompareResponse",
    "HttpValidationError",
    "ImageLikenessMatchResponse",
    "ImportResultEntry",
    "ImportStartResponse",
    "ImportStatusResponse",
    "ListPictureTagsResponse",
    "MessageResponse",
    "PictureCountResponse",
    "PictureDeleteResponse",
    "PictureFullMetadataResponse",
    "PictureMetadataResponse",
    "PicturePatchResponse",
    "PictureSetAddPictureResponse",
    "PictureSetBulkAddResponse",
    "PictureSetBulkReplaceResponse",
    "PictureSetCreateResponse",
    "PictureSetDeleteResponse",
    "PictureSetMembersResponse",
    "PictureSetPicturesResponse",
    "PictureSetRemovePictureResponse",
    "PictureSetResponse",
    "PictureSetUpdateResponse",
    "PictureTagsResponse",
    "ProjectAttachmentResponse",
    "ProjectDeleteResponse",
    "ProjectMembershipResponse",
    "ProjectPictureSetResponse",
    "ProjectResponse",
    "ProjectSummaryResponse",
    "RegistrationStatusResponse",
    "RestorePreviewResource",
    "RestorePreviewResponse",
    "RestorePreviewSnapshot",
    "RestoreReportResponse",
    "ScrapheapDeleteResponse",
    "ScrapheapRestoreResponse",
    "SessionStatusResponse",
    "SetProjectForPicturesResponse",
    "SnapshotResponse",
    "SnapshotsStatusResponse",
    "SortMechanismResponse",
    "StackOrderResponse",
    "StackResponse",
    "StreamPicturesResponse",
    "TagCountResponse",
    "TagItemResponse",
    "ValidationError",
    "ValidationErrorLocItem",
    "VersionResponse",
]
