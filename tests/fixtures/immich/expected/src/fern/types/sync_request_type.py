

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncRequestType(enum.StrEnum):
    """
    Sync request type
    """

    ALBUMS_V1 = "AlbumsV1"
    ALBUMS_V2 = "AlbumsV2"
    ALBUM_USERS_V1 = "AlbumUsersV1"
    ALBUM_TO_ASSETS_V1 = "AlbumToAssetsV1"
    ALBUM_ASSETS_V1 = "AlbumAssetsV1"
    ALBUM_ASSETS_V2 = "AlbumAssetsV2"
    ALBUM_ASSET_EXIFS_V1 = "AlbumAssetExifsV1"
    ASSETS_V1 = "AssetsV1"
    ASSETS_V2 = "AssetsV2"
    ASSET_EXIFS_V1 = "AssetExifsV1"
    ASSET_EDITS_V1 = "AssetEditsV1"
    ASSET_METADATA_V1 = "AssetMetadataV1"
    ASSET_OCR_V1 = "AssetOcrV1"
    AUTH_USERS_V1 = "AuthUsersV1"
    AUTH_USERS_V2 = "AuthUsersV2"
    MEMORIES_V1 = "MemoriesV1"
    MEMORY_TO_ASSETS_V1 = "MemoryToAssetsV1"
    PARTNERS_V1 = "PartnersV1"
    PARTNER_ASSETS_V1 = "PartnerAssetsV1"
    PARTNER_ASSETS_V2 = "PartnerAssetsV2"
    PARTNER_ASSET_EXIFS_V1 = "PartnerAssetExifsV1"
    PARTNER_STACKS_V1 = "PartnerStacksV1"
    STACKS_V1 = "StacksV1"
    USERS_V1 = "UsersV1"
    PEOPLE_V1 = "PeopleV1"
    ASSET_FACES_V1 = "AssetFacesV1"
    ASSET_FACES_V2 = "AssetFacesV2"
    ASSET_FACES_V3 = "AssetFacesV3"
    USER_METADATA_V1 = "UserMetadataV1"

    def visit(
        self,
        albums_v1: typing.Callable[[], T_Result],
        albums_v2: typing.Callable[[], T_Result],
        album_users_v1: typing.Callable[[], T_Result],
        album_to_assets_v1: typing.Callable[[], T_Result],
        album_assets_v1: typing.Callable[[], T_Result],
        album_assets_v2: typing.Callable[[], T_Result],
        album_asset_exifs_v1: typing.Callable[[], T_Result],
        assets_v1: typing.Callable[[], T_Result],
        assets_v2: typing.Callable[[], T_Result],
        asset_exifs_v1: typing.Callable[[], T_Result],
        asset_edits_v1: typing.Callable[[], T_Result],
        asset_metadata_v1: typing.Callable[[], T_Result],
        asset_ocr_v1: typing.Callable[[], T_Result],
        auth_users_v1: typing.Callable[[], T_Result],
        auth_users_v2: typing.Callable[[], T_Result],
        memories_v1: typing.Callable[[], T_Result],
        memory_to_assets_v1: typing.Callable[[], T_Result],
        partners_v1: typing.Callable[[], T_Result],
        partner_assets_v1: typing.Callable[[], T_Result],
        partner_assets_v2: typing.Callable[[], T_Result],
        partner_asset_exifs_v1: typing.Callable[[], T_Result],
        partner_stacks_v1: typing.Callable[[], T_Result],
        stacks_v1: typing.Callable[[], T_Result],
        users_v1: typing.Callable[[], T_Result],
        people_v1: typing.Callable[[], T_Result],
        asset_faces_v1: typing.Callable[[], T_Result],
        asset_faces_v2: typing.Callable[[], T_Result],
        asset_faces_v3: typing.Callable[[], T_Result],
        user_metadata_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncRequestType.ALBUMS_V1:
            return albums_v1()
        if self is SyncRequestType.ALBUMS_V2:
            return albums_v2()
        if self is SyncRequestType.ALBUM_USERS_V1:
            return album_users_v1()
        if self is SyncRequestType.ALBUM_TO_ASSETS_V1:
            return album_to_assets_v1()
        if self is SyncRequestType.ALBUM_ASSETS_V1:
            return album_assets_v1()
        if self is SyncRequestType.ALBUM_ASSETS_V2:
            return album_assets_v2()
        if self is SyncRequestType.ALBUM_ASSET_EXIFS_V1:
            return album_asset_exifs_v1()
        if self is SyncRequestType.ASSETS_V1:
            return assets_v1()
        if self is SyncRequestType.ASSETS_V2:
            return assets_v2()
        if self is SyncRequestType.ASSET_EXIFS_V1:
            return asset_exifs_v1()
        if self is SyncRequestType.ASSET_EDITS_V1:
            return asset_edits_v1()
        if self is SyncRequestType.ASSET_METADATA_V1:
            return asset_metadata_v1()
        if self is SyncRequestType.ASSET_OCR_V1:
            return asset_ocr_v1()
        if self is SyncRequestType.AUTH_USERS_V1:
            return auth_users_v1()
        if self is SyncRequestType.AUTH_USERS_V2:
            return auth_users_v2()
        if self is SyncRequestType.MEMORIES_V1:
            return memories_v1()
        if self is SyncRequestType.MEMORY_TO_ASSETS_V1:
            return memory_to_assets_v1()
        if self is SyncRequestType.PARTNERS_V1:
            return partners_v1()
        if self is SyncRequestType.PARTNER_ASSETS_V1:
            return partner_assets_v1()
        if self is SyncRequestType.PARTNER_ASSETS_V2:
            return partner_assets_v2()
        if self is SyncRequestType.PARTNER_ASSET_EXIFS_V1:
            return partner_asset_exifs_v1()
        if self is SyncRequestType.PARTNER_STACKS_V1:
            return partner_stacks_v1()
        if self is SyncRequestType.STACKS_V1:
            return stacks_v1()
        if self is SyncRequestType.USERS_V1:
            return users_v1()
        if self is SyncRequestType.PEOPLE_V1:
            return people_v1()
        if self is SyncRequestType.ASSET_FACES_V1:
            return asset_faces_v1()
        if self is SyncRequestType.ASSET_FACES_V2:
            return asset_faces_v2()
        if self is SyncRequestType.ASSET_FACES_V3:
            return asset_faces_v3()
        if self is SyncRequestType.USER_METADATA_V1:
            return user_metadata_v1()
