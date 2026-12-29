

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEntityType(enum.StrEnum):
    """
    Sync entity type
    """

    AUTH_USER_V1 = "AuthUserV1"
    AUTH_USER_V2 = "AuthUserV2"
    USER_V1 = "UserV1"
    USER_DELETE_V1 = "UserDeleteV1"
    ASSET_V1 = "AssetV1"
    ASSET_V2 = "AssetV2"
    ASSET_DELETE_V1 = "AssetDeleteV1"
    ASSET_EXIF_V1 = "AssetExifV1"
    ASSET_EDIT_V1 = "AssetEditV1"
    ASSET_EDIT_DELETE_V1 = "AssetEditDeleteV1"
    ASSET_METADATA_V1 = "AssetMetadataV1"
    ASSET_METADATA_DELETE_V1 = "AssetMetadataDeleteV1"
    ASSET_OCR_V1 = "AssetOcrV1"
    ASSET_OCR_DELETE_V1 = "AssetOcrDeleteV1"
    PARTNER_V1 = "PartnerV1"
    PARTNER_DELETE_V1 = "PartnerDeleteV1"
    PARTNER_ASSET_V1 = "PartnerAssetV1"
    PARTNER_ASSET_V2 = "PartnerAssetV2"
    PARTNER_ASSET_BACKFILL_V1 = "PartnerAssetBackfillV1"
    PARTNER_ASSET_BACKFILL_V2 = "PartnerAssetBackfillV2"
    PARTNER_ASSET_DELETE_V1 = "PartnerAssetDeleteV1"
    PARTNER_ASSET_EXIF_V1 = "PartnerAssetExifV1"
    PARTNER_ASSET_EXIF_BACKFILL_V1 = "PartnerAssetExifBackfillV1"
    PARTNER_STACK_BACKFILL_V1 = "PartnerStackBackfillV1"
    PARTNER_STACK_DELETE_V1 = "PartnerStackDeleteV1"
    PARTNER_STACK_V1 = "PartnerStackV1"
    ALBUM_V1 = "AlbumV1"
    ALBUM_V2 = "AlbumV2"
    ALBUM_DELETE_V1 = "AlbumDeleteV1"
    ALBUM_USER_V1 = "AlbumUserV1"
    ALBUM_USER_BACKFILL_V1 = "AlbumUserBackfillV1"
    ALBUM_USER_DELETE_V1 = "AlbumUserDeleteV1"
    ALBUM_ASSET_CREATE_V1 = "AlbumAssetCreateV1"
    ALBUM_ASSET_CREATE_V2 = "AlbumAssetCreateV2"
    ALBUM_ASSET_UPDATE_V1 = "AlbumAssetUpdateV1"
    ALBUM_ASSET_UPDATE_V2 = "AlbumAssetUpdateV2"
    ALBUM_ASSET_BACKFILL_V1 = "AlbumAssetBackfillV1"
    ALBUM_ASSET_BACKFILL_V2 = "AlbumAssetBackfillV2"
    ALBUM_ASSET_EXIF_CREATE_V1 = "AlbumAssetExifCreateV1"
    ALBUM_ASSET_EXIF_UPDATE_V1 = "AlbumAssetExifUpdateV1"
    ALBUM_ASSET_EXIF_BACKFILL_V1 = "AlbumAssetExifBackfillV1"
    ALBUM_TO_ASSET_V1 = "AlbumToAssetV1"
    ALBUM_TO_ASSET_DELETE_V1 = "AlbumToAssetDeleteV1"
    ALBUM_TO_ASSET_BACKFILL_V1 = "AlbumToAssetBackfillV1"
    MEMORY_V1 = "MemoryV1"
    MEMORY_DELETE_V1 = "MemoryDeleteV1"
    MEMORY_TO_ASSET_V1 = "MemoryToAssetV1"
    MEMORY_TO_ASSET_DELETE_V1 = "MemoryToAssetDeleteV1"
    STACK_V1 = "StackV1"
    STACK_DELETE_V1 = "StackDeleteV1"
    PERSON_V1 = "PersonV1"
    PERSON_DELETE_V1 = "PersonDeleteV1"
    ASSET_FACE_V1 = "AssetFaceV1"
    ASSET_FACE_V2 = "AssetFaceV2"
    ASSET_FACE_V3 = "AssetFaceV3"
    ASSET_FACE_DELETE_V1 = "AssetFaceDeleteV1"
    USER_METADATA_V1 = "UserMetadataV1"
    USER_METADATA_DELETE_V1 = "UserMetadataDeleteV1"
    SYNC_ACK_V1 = "SyncAckV1"
    SYNC_RESET_V1 = "SyncResetV1"
    SYNC_COMPLETE_V1 = "SyncCompleteV1"

    def visit(
        self,
        auth_user_v1: typing.Callable[[], T_Result],
        auth_user_v2: typing.Callable[[], T_Result],
        user_v1: typing.Callable[[], T_Result],
        user_delete_v1: typing.Callable[[], T_Result],
        asset_v1: typing.Callable[[], T_Result],
        asset_v2: typing.Callable[[], T_Result],
        asset_delete_v1: typing.Callable[[], T_Result],
        asset_exif_v1: typing.Callable[[], T_Result],
        asset_edit_v1: typing.Callable[[], T_Result],
        asset_edit_delete_v1: typing.Callable[[], T_Result],
        asset_metadata_v1: typing.Callable[[], T_Result],
        asset_metadata_delete_v1: typing.Callable[[], T_Result],
        asset_ocr_v1: typing.Callable[[], T_Result],
        asset_ocr_delete_v1: typing.Callable[[], T_Result],
        partner_v1: typing.Callable[[], T_Result],
        partner_delete_v1: typing.Callable[[], T_Result],
        partner_asset_v1: typing.Callable[[], T_Result],
        partner_asset_v2: typing.Callable[[], T_Result],
        partner_asset_backfill_v1: typing.Callable[[], T_Result],
        partner_asset_backfill_v2: typing.Callable[[], T_Result],
        partner_asset_delete_v1: typing.Callable[[], T_Result],
        partner_asset_exif_v1: typing.Callable[[], T_Result],
        partner_asset_exif_backfill_v1: typing.Callable[[], T_Result],
        partner_stack_backfill_v1: typing.Callable[[], T_Result],
        partner_stack_delete_v1: typing.Callable[[], T_Result],
        partner_stack_v1: typing.Callable[[], T_Result],
        album_v1: typing.Callable[[], T_Result],
        album_v2: typing.Callable[[], T_Result],
        album_delete_v1: typing.Callable[[], T_Result],
        album_user_v1: typing.Callable[[], T_Result],
        album_user_backfill_v1: typing.Callable[[], T_Result],
        album_user_delete_v1: typing.Callable[[], T_Result],
        album_asset_create_v1: typing.Callable[[], T_Result],
        album_asset_create_v2: typing.Callable[[], T_Result],
        album_asset_update_v1: typing.Callable[[], T_Result],
        album_asset_update_v2: typing.Callable[[], T_Result],
        album_asset_backfill_v1: typing.Callable[[], T_Result],
        album_asset_backfill_v2: typing.Callable[[], T_Result],
        album_asset_exif_create_v1: typing.Callable[[], T_Result],
        album_asset_exif_update_v1: typing.Callable[[], T_Result],
        album_asset_exif_backfill_v1: typing.Callable[[], T_Result],
        album_to_asset_v1: typing.Callable[[], T_Result],
        album_to_asset_delete_v1: typing.Callable[[], T_Result],
        album_to_asset_backfill_v1: typing.Callable[[], T_Result],
        memory_v1: typing.Callable[[], T_Result],
        memory_delete_v1: typing.Callable[[], T_Result],
        memory_to_asset_v1: typing.Callable[[], T_Result],
        memory_to_asset_delete_v1: typing.Callable[[], T_Result],
        stack_v1: typing.Callable[[], T_Result],
        stack_delete_v1: typing.Callable[[], T_Result],
        person_v1: typing.Callable[[], T_Result],
        person_delete_v1: typing.Callable[[], T_Result],
        asset_face_v1: typing.Callable[[], T_Result],
        asset_face_v2: typing.Callable[[], T_Result],
        asset_face_v3: typing.Callable[[], T_Result],
        asset_face_delete_v1: typing.Callable[[], T_Result],
        user_metadata_v1: typing.Callable[[], T_Result],
        user_metadata_delete_v1: typing.Callable[[], T_Result],
        sync_ack_v1: typing.Callable[[], T_Result],
        sync_reset_v1: typing.Callable[[], T_Result],
        sync_complete_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncEntityType.AUTH_USER_V1:
            return auth_user_v1()
        if self is SyncEntityType.AUTH_USER_V2:
            return auth_user_v2()
        if self is SyncEntityType.USER_V1:
            return user_v1()
        if self is SyncEntityType.USER_DELETE_V1:
            return user_delete_v1()
        if self is SyncEntityType.ASSET_V1:
            return asset_v1()
        if self is SyncEntityType.ASSET_V2:
            return asset_v2()
        if self is SyncEntityType.ASSET_DELETE_V1:
            return asset_delete_v1()
        if self is SyncEntityType.ASSET_EXIF_V1:
            return asset_exif_v1()
        if self is SyncEntityType.ASSET_EDIT_V1:
            return asset_edit_v1()
        if self is SyncEntityType.ASSET_EDIT_DELETE_V1:
            return asset_edit_delete_v1()
        if self is SyncEntityType.ASSET_METADATA_V1:
            return asset_metadata_v1()
        if self is SyncEntityType.ASSET_METADATA_DELETE_V1:
            return asset_metadata_delete_v1()
        if self is SyncEntityType.ASSET_OCR_V1:
            return asset_ocr_v1()
        if self is SyncEntityType.ASSET_OCR_DELETE_V1:
            return asset_ocr_delete_v1()
        if self is SyncEntityType.PARTNER_V1:
            return partner_v1()
        if self is SyncEntityType.PARTNER_DELETE_V1:
            return partner_delete_v1()
        if self is SyncEntityType.PARTNER_ASSET_V1:
            return partner_asset_v1()
        if self is SyncEntityType.PARTNER_ASSET_V2:
            return partner_asset_v2()
        if self is SyncEntityType.PARTNER_ASSET_BACKFILL_V1:
            return partner_asset_backfill_v1()
        if self is SyncEntityType.PARTNER_ASSET_BACKFILL_V2:
            return partner_asset_backfill_v2()
        if self is SyncEntityType.PARTNER_ASSET_DELETE_V1:
            return partner_asset_delete_v1()
        if self is SyncEntityType.PARTNER_ASSET_EXIF_V1:
            return partner_asset_exif_v1()
        if self is SyncEntityType.PARTNER_ASSET_EXIF_BACKFILL_V1:
            return partner_asset_exif_backfill_v1()
        if self is SyncEntityType.PARTNER_STACK_BACKFILL_V1:
            return partner_stack_backfill_v1()
        if self is SyncEntityType.PARTNER_STACK_DELETE_V1:
            return partner_stack_delete_v1()
        if self is SyncEntityType.PARTNER_STACK_V1:
            return partner_stack_v1()
        if self is SyncEntityType.ALBUM_V1:
            return album_v1()
        if self is SyncEntityType.ALBUM_V2:
            return album_v2()
        if self is SyncEntityType.ALBUM_DELETE_V1:
            return album_delete_v1()
        if self is SyncEntityType.ALBUM_USER_V1:
            return album_user_v1()
        if self is SyncEntityType.ALBUM_USER_BACKFILL_V1:
            return album_user_backfill_v1()
        if self is SyncEntityType.ALBUM_USER_DELETE_V1:
            return album_user_delete_v1()
        if self is SyncEntityType.ALBUM_ASSET_CREATE_V1:
            return album_asset_create_v1()
        if self is SyncEntityType.ALBUM_ASSET_CREATE_V2:
            return album_asset_create_v2()
        if self is SyncEntityType.ALBUM_ASSET_UPDATE_V1:
            return album_asset_update_v1()
        if self is SyncEntityType.ALBUM_ASSET_UPDATE_V2:
            return album_asset_update_v2()
        if self is SyncEntityType.ALBUM_ASSET_BACKFILL_V1:
            return album_asset_backfill_v1()
        if self is SyncEntityType.ALBUM_ASSET_BACKFILL_V2:
            return album_asset_backfill_v2()
        if self is SyncEntityType.ALBUM_ASSET_EXIF_CREATE_V1:
            return album_asset_exif_create_v1()
        if self is SyncEntityType.ALBUM_ASSET_EXIF_UPDATE_V1:
            return album_asset_exif_update_v1()
        if self is SyncEntityType.ALBUM_ASSET_EXIF_BACKFILL_V1:
            return album_asset_exif_backfill_v1()
        if self is SyncEntityType.ALBUM_TO_ASSET_V1:
            return album_to_asset_v1()
        if self is SyncEntityType.ALBUM_TO_ASSET_DELETE_V1:
            return album_to_asset_delete_v1()
        if self is SyncEntityType.ALBUM_TO_ASSET_BACKFILL_V1:
            return album_to_asset_backfill_v1()
        if self is SyncEntityType.MEMORY_V1:
            return memory_v1()
        if self is SyncEntityType.MEMORY_DELETE_V1:
            return memory_delete_v1()
        if self is SyncEntityType.MEMORY_TO_ASSET_V1:
            return memory_to_asset_v1()
        if self is SyncEntityType.MEMORY_TO_ASSET_DELETE_V1:
            return memory_to_asset_delete_v1()
        if self is SyncEntityType.STACK_V1:
            return stack_v1()
        if self is SyncEntityType.STACK_DELETE_V1:
            return stack_delete_v1()
        if self is SyncEntityType.PERSON_V1:
            return person_v1()
        if self is SyncEntityType.PERSON_DELETE_V1:
            return person_delete_v1()
        if self is SyncEntityType.ASSET_FACE_V1:
            return asset_face_v1()
        if self is SyncEntityType.ASSET_FACE_V2:
            return asset_face_v2()
        if self is SyncEntityType.ASSET_FACE_V3:
            return asset_face_v3()
        if self is SyncEntityType.ASSET_FACE_DELETE_V1:
            return asset_face_delete_v1()
        if self is SyncEntityType.USER_METADATA_V1:
            return user_metadata_v1()
        if self is SyncEntityType.USER_METADATA_DELETE_V1:
            return user_metadata_delete_v1()
        if self is SyncEntityType.SYNC_ACK_V1:
            return sync_ack_v1()
        if self is SyncEntityType.SYNC_RESET_V1:
            return sync_reset_v1()
        if self is SyncEntityType.SYNC_COMPLETE_V1:
            return sync_complete_v1()
