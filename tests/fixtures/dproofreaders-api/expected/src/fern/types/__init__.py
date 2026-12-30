



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .charsuite import Charsuite
    from .checkin_response import CheckinResponse
    from .error import Error
    from .image_source import ImageSource
    from .page_text_state import PageTextState
    from .project import Project
    from .project_artifacts import ProjectArtifacts
    from .project_artifacts_item import ProjectArtifactsItem
    from .project_comment_format import ProjectCommentFormat
    from .project_page import ProjectPage
    from .project_page_detail import ProjectPageDetail
    from .project_page_index import ProjectPageIndex
    from .project_page_round_detail import ProjectPageRoundDetail
    from .project_stats import ProjectStats
    from .project_transition import ProjectTransition
    from .project_transition_event_type import ProjectTransitionEventType
    from .proof_page import ProofPage
    from .proof_page_language_direction import ProofPageLanguageDirection
    from .release_queue_detail import ReleaseQueueDetail
    from .site_round_stats import SiteRoundStats
    from .site_stats import SiteStats
    from .special_day import SpecialDay
    from .user_round_stats import UserRoundStats
    from .wordlist import Wordlist
_dynamic_imports: typing.Dict[str, str] = {
    "Charsuite": ".charsuite",
    "CheckinResponse": ".checkin_response",
    "Error": ".error",
    "ImageSource": ".image_source",
    "PageTextState": ".page_text_state",
    "Project": ".project",
    "ProjectArtifacts": ".project_artifacts",
    "ProjectArtifactsItem": ".project_artifacts_item",
    "ProjectCommentFormat": ".project_comment_format",
    "ProjectPage": ".project_page",
    "ProjectPageDetail": ".project_page_detail",
    "ProjectPageIndex": ".project_page_index",
    "ProjectPageRoundDetail": ".project_page_round_detail",
    "ProjectStats": ".project_stats",
    "ProjectTransition": ".project_transition",
    "ProjectTransitionEventType": ".project_transition_event_type",
    "ProofPage": ".proof_page",
    "ProofPageLanguageDirection": ".proof_page_language_direction",
    "ReleaseQueueDetail": ".release_queue_detail",
    "SiteRoundStats": ".site_round_stats",
    "SiteStats": ".site_stats",
    "SpecialDay": ".special_day",
    "UserRoundStats": ".user_round_stats",
    "Wordlist": ".wordlist",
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
    "Charsuite",
    "CheckinResponse",
    "Error",
    "ImageSource",
    "PageTextState",
    "Project",
    "ProjectArtifacts",
    "ProjectArtifactsItem",
    "ProjectCommentFormat",
    "ProjectPage",
    "ProjectPageDetail",
    "ProjectPageIndex",
    "ProjectPageRoundDetail",
    "ProjectStats",
    "ProjectTransition",
    "ProjectTransitionEventType",
    "ProofPage",
    "ProofPageLanguageDirection",
    "ReleaseQueueDetail",
    "SiteRoundStats",
    "SiteStats",
    "SpecialDay",
    "UserRoundStats",
    "Wordlist",
]
