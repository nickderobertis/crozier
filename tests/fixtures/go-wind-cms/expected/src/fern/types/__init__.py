



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .authentication_service_v1login_request import AuthenticationServiceV1LoginRequest
    from .authentication_service_v1login_request_client_type import AuthenticationServiceV1LoginRequestClientType
    from .authentication_service_v1login_request_grant_type import AuthenticationServiceV1LoginRequestGrantType
    from .authentication_service_v1login_response import AuthenticationServiceV1LoginResponse
    from .authentication_service_v1login_response_token_type import AuthenticationServiceV1LoginResponseTokenType
    from .comment_service_v1comment import CommentServiceV1Comment
    from .comment_service_v1comment_author_type import CommentServiceV1CommentAuthorType
    from .comment_service_v1comment_content_type import CommentServiceV1CommentContentType
    from .comment_service_v1comment_status import CommentServiceV1CommentStatus
    from .comment_service_v1list_comment_response import CommentServiceV1ListCommentResponse
    from .content_service_v1category import ContentServiceV1Category
    from .content_service_v1category_status import ContentServiceV1CategoryStatus
    from .content_service_v1category_translation import ContentServiceV1CategoryTranslation
    from .content_service_v1list_category_response import ContentServiceV1ListCategoryResponse
    from .content_service_v1list_page_response import ContentServiceV1ListPageResponse
    from .content_service_v1list_post_response import ContentServiceV1ListPostResponse
    from .content_service_v1list_tag_response import ContentServiceV1ListTagResponse
    from .content_service_v1page import ContentServiceV1Page
    from .content_service_v1page_editor_type import ContentServiceV1PageEditorType
    from .content_service_v1page_status import ContentServiceV1PageStatus
    from .content_service_v1page_translation import ContentServiceV1PageTranslation
    from .content_service_v1page_type import ContentServiceV1PageType
    from .content_service_v1post import ContentServiceV1Post
    from .content_service_v1post_editor_type import ContentServiceV1PostEditorType
    from .content_service_v1post_status import ContentServiceV1PostStatus
    from .content_service_v1post_translation import ContentServiceV1PostTranslation
    from .content_service_v1search_post_hit import ContentServiceV1SearchPostHit
    from .content_service_v1search_posts_response import ContentServiceV1SearchPostsResponse
    from .content_service_v1section import ContentServiceV1Section
    from .content_service_v1section_translation import ContentServiceV1SectionTranslation
    from .content_service_v1section_type import ContentServiceV1SectionType
    from .content_service_v1seo_meta import ContentServiceV1SeoMeta
    from .content_service_v1tag import ContentServiceV1Tag
    from .content_service_v1tag_status import ContentServiceV1TagStatus
    from .content_service_v1tag_translation import ContentServiceV1TagTranslation
    from .identity_service_v1bind_email_request import IdentityServiceV1BindEmailRequest
    from .identity_service_v1bind_phone_request import IdentityServiceV1BindPhoneRequest
    from .identity_service_v1email_verification import IdentityServiceV1EmailVerification
    from .identity_service_v1phone_verification import IdentityServiceV1PhoneVerification
    from .identity_service_v1user import IdentityServiceV1User
    from .identity_service_v1user_gender import IdentityServiceV1UserGender
    from .identity_service_v1user_status import IdentityServiceV1UserStatus
    from .interaction_service_v1count_map import InteractionServiceV1CountMap
    from .interaction_service_v1get_counts_response import InteractionServiceV1GetCountsResponse
    from .interaction_service_v1get_interaction_status_response import InteractionServiceV1GetInteractionStatusResponse
    from .interaction_service_v1interaction_status import InteractionServiceV1InteractionStatus
    from .interaction_service_v1like_request import InteractionServiceV1LikeRequest
    from .interaction_service_v1like_request_target_type import InteractionServiceV1LikeRequestTargetType
    from .interaction_service_v1like_response import InteractionServiceV1LikeResponse
    from .interaction_service_v1metric_count import InteractionServiceV1MetricCount
    from .interaction_service_v1metric_count_metric import InteractionServiceV1MetricCountMetric
    from .interaction_service_v1watch_request import InteractionServiceV1WatchRequest
    from .interaction_service_v1watch_response import InteractionServiceV1WatchResponse
    from .kratos_status import KratosStatus
    from .site_service_v1list_navigation_response import SiteServiceV1ListNavigationResponse
    from .site_service_v1list_site_response import SiteServiceV1ListSiteResponse
    from .site_service_v1navigation import SiteServiceV1Navigation
    from .site_service_v1navigation_item import SiteServiceV1NavigationItem
    from .site_service_v1navigation_item_link_type import SiteServiceV1NavigationItemLinkType
    from .site_service_v1navigation_location import SiteServiceV1NavigationLocation
    from .site_service_v1site import SiteServiceV1Site
    from .site_service_v1site_status import SiteServiceV1SiteStatus
    from .storage_service_v1download_file_response import StorageServiceV1DownloadFileResponse
    from .storage_service_v1presign_option import StorageServiceV1PresignOption
    from .storage_service_v1storage_object import StorageServiceV1StorageObject
    from .storage_service_v1upload_file_request import StorageServiceV1UploadFileRequest
    from .storage_service_v1upload_file_response import StorageServiceV1UploadFileResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AuthenticationServiceV1LoginRequest": ".authentication_service_v1login_request",
    "AuthenticationServiceV1LoginRequestClientType": ".authentication_service_v1login_request_client_type",
    "AuthenticationServiceV1LoginRequestGrantType": ".authentication_service_v1login_request_grant_type",
    "AuthenticationServiceV1LoginResponse": ".authentication_service_v1login_response",
    "AuthenticationServiceV1LoginResponseTokenType": ".authentication_service_v1login_response_token_type",
    "CommentServiceV1Comment": ".comment_service_v1comment",
    "CommentServiceV1CommentAuthorType": ".comment_service_v1comment_author_type",
    "CommentServiceV1CommentContentType": ".comment_service_v1comment_content_type",
    "CommentServiceV1CommentStatus": ".comment_service_v1comment_status",
    "CommentServiceV1ListCommentResponse": ".comment_service_v1list_comment_response",
    "ContentServiceV1Category": ".content_service_v1category",
    "ContentServiceV1CategoryStatus": ".content_service_v1category_status",
    "ContentServiceV1CategoryTranslation": ".content_service_v1category_translation",
    "ContentServiceV1ListCategoryResponse": ".content_service_v1list_category_response",
    "ContentServiceV1ListPageResponse": ".content_service_v1list_page_response",
    "ContentServiceV1ListPostResponse": ".content_service_v1list_post_response",
    "ContentServiceV1ListTagResponse": ".content_service_v1list_tag_response",
    "ContentServiceV1Page": ".content_service_v1page",
    "ContentServiceV1PageEditorType": ".content_service_v1page_editor_type",
    "ContentServiceV1PageStatus": ".content_service_v1page_status",
    "ContentServiceV1PageTranslation": ".content_service_v1page_translation",
    "ContentServiceV1PageType": ".content_service_v1page_type",
    "ContentServiceV1Post": ".content_service_v1post",
    "ContentServiceV1PostEditorType": ".content_service_v1post_editor_type",
    "ContentServiceV1PostStatus": ".content_service_v1post_status",
    "ContentServiceV1PostTranslation": ".content_service_v1post_translation",
    "ContentServiceV1SearchPostHit": ".content_service_v1search_post_hit",
    "ContentServiceV1SearchPostsResponse": ".content_service_v1search_posts_response",
    "ContentServiceV1Section": ".content_service_v1section",
    "ContentServiceV1SectionTranslation": ".content_service_v1section_translation",
    "ContentServiceV1SectionType": ".content_service_v1section_type",
    "ContentServiceV1SeoMeta": ".content_service_v1seo_meta",
    "ContentServiceV1Tag": ".content_service_v1tag",
    "ContentServiceV1TagStatus": ".content_service_v1tag_status",
    "ContentServiceV1TagTranslation": ".content_service_v1tag_translation",
    "IdentityServiceV1BindEmailRequest": ".identity_service_v1bind_email_request",
    "IdentityServiceV1BindPhoneRequest": ".identity_service_v1bind_phone_request",
    "IdentityServiceV1EmailVerification": ".identity_service_v1email_verification",
    "IdentityServiceV1PhoneVerification": ".identity_service_v1phone_verification",
    "IdentityServiceV1User": ".identity_service_v1user",
    "IdentityServiceV1UserGender": ".identity_service_v1user_gender",
    "IdentityServiceV1UserStatus": ".identity_service_v1user_status",
    "InteractionServiceV1CountMap": ".interaction_service_v1count_map",
    "InteractionServiceV1GetCountsResponse": ".interaction_service_v1get_counts_response",
    "InteractionServiceV1GetInteractionStatusResponse": ".interaction_service_v1get_interaction_status_response",
    "InteractionServiceV1InteractionStatus": ".interaction_service_v1interaction_status",
    "InteractionServiceV1LikeRequest": ".interaction_service_v1like_request",
    "InteractionServiceV1LikeRequestTargetType": ".interaction_service_v1like_request_target_type",
    "InteractionServiceV1LikeResponse": ".interaction_service_v1like_response",
    "InteractionServiceV1MetricCount": ".interaction_service_v1metric_count",
    "InteractionServiceV1MetricCountMetric": ".interaction_service_v1metric_count_metric",
    "InteractionServiceV1WatchRequest": ".interaction_service_v1watch_request",
    "InteractionServiceV1WatchResponse": ".interaction_service_v1watch_response",
    "KratosStatus": ".kratos_status",
    "SiteServiceV1ListNavigationResponse": ".site_service_v1list_navigation_response",
    "SiteServiceV1ListSiteResponse": ".site_service_v1list_site_response",
    "SiteServiceV1Navigation": ".site_service_v1navigation",
    "SiteServiceV1NavigationItem": ".site_service_v1navigation_item",
    "SiteServiceV1NavigationItemLinkType": ".site_service_v1navigation_item_link_type",
    "SiteServiceV1NavigationLocation": ".site_service_v1navigation_location",
    "SiteServiceV1Site": ".site_service_v1site",
    "SiteServiceV1SiteStatus": ".site_service_v1site_status",
    "StorageServiceV1DownloadFileResponse": ".storage_service_v1download_file_response",
    "StorageServiceV1PresignOption": ".storage_service_v1presign_option",
    "StorageServiceV1StorageObject": ".storage_service_v1storage_object",
    "StorageServiceV1UploadFileRequest": ".storage_service_v1upload_file_request",
    "StorageServiceV1UploadFileResponse": ".storage_service_v1upload_file_response",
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
    "AuthenticationServiceV1LoginRequest",
    "AuthenticationServiceV1LoginRequestClientType",
    "AuthenticationServiceV1LoginRequestGrantType",
    "AuthenticationServiceV1LoginResponse",
    "AuthenticationServiceV1LoginResponseTokenType",
    "CommentServiceV1Comment",
    "CommentServiceV1CommentAuthorType",
    "CommentServiceV1CommentContentType",
    "CommentServiceV1CommentStatus",
    "CommentServiceV1ListCommentResponse",
    "ContentServiceV1Category",
    "ContentServiceV1CategoryStatus",
    "ContentServiceV1CategoryTranslation",
    "ContentServiceV1ListCategoryResponse",
    "ContentServiceV1ListPageResponse",
    "ContentServiceV1ListPostResponse",
    "ContentServiceV1ListTagResponse",
    "ContentServiceV1Page",
    "ContentServiceV1PageEditorType",
    "ContentServiceV1PageStatus",
    "ContentServiceV1PageTranslation",
    "ContentServiceV1PageType",
    "ContentServiceV1Post",
    "ContentServiceV1PostEditorType",
    "ContentServiceV1PostStatus",
    "ContentServiceV1PostTranslation",
    "ContentServiceV1SearchPostHit",
    "ContentServiceV1SearchPostsResponse",
    "ContentServiceV1Section",
    "ContentServiceV1SectionTranslation",
    "ContentServiceV1SectionType",
    "ContentServiceV1SeoMeta",
    "ContentServiceV1Tag",
    "ContentServiceV1TagStatus",
    "ContentServiceV1TagTranslation",
    "IdentityServiceV1BindEmailRequest",
    "IdentityServiceV1BindPhoneRequest",
    "IdentityServiceV1EmailVerification",
    "IdentityServiceV1PhoneVerification",
    "IdentityServiceV1User",
    "IdentityServiceV1UserGender",
    "IdentityServiceV1UserStatus",
    "InteractionServiceV1CountMap",
    "InteractionServiceV1GetCountsResponse",
    "InteractionServiceV1GetInteractionStatusResponse",
    "InteractionServiceV1InteractionStatus",
    "InteractionServiceV1LikeRequest",
    "InteractionServiceV1LikeRequestTargetType",
    "InteractionServiceV1LikeResponse",
    "InteractionServiceV1MetricCount",
    "InteractionServiceV1MetricCountMetric",
    "InteractionServiceV1WatchRequest",
    "InteractionServiceV1WatchResponse",
    "KratosStatus",
    "SiteServiceV1ListNavigationResponse",
    "SiteServiceV1ListSiteResponse",
    "SiteServiceV1Navigation",
    "SiteServiceV1NavigationItem",
    "SiteServiceV1NavigationItemLinkType",
    "SiteServiceV1NavigationLocation",
    "SiteServiceV1Site",
    "SiteServiceV1SiteStatus",
    "StorageServiceV1DownloadFileResponse",
    "StorageServiceV1PresignOption",
    "StorageServiceV1StorageObject",
    "StorageServiceV1UploadFileRequest",
    "StorageServiceV1UploadFileResponse",
]
