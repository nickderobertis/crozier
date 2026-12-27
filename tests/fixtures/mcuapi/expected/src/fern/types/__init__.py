



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .character import Character
    from .health import Health
    from .health_database import HealthDatabase
    from .health_status import HealthStatus
    from .link import Link
    from .movie import Movie
    from .person import Person
    from .post_credit_scene import PostCreditScene
    from .problem import Problem
    from .resource_links import ResourceLinks
    from .resource_links_value import ResourceLinksValue
    from .stats import Stats
    from .timeline_continuity import TimelineContinuity
    from .timeline_entry import TimelineEntry
    from .title_item import TitleItem
    from .title_item_type import TitleItemType
    from .tv_show import TvShow
    from .upcoming_item import UpcomingItem
    from .upcoming_item_type import UpcomingItemType
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "Character": ".character",
    "Health": ".health",
    "HealthDatabase": ".health_database",
    "HealthStatus": ".health_status",
    "Link": ".link",
    "Movie": ".movie",
    "Person": ".person",
    "PostCreditScene": ".post_credit_scene",
    "Problem": ".problem",
    "ResourceLinks": ".resource_links",
    "ResourceLinksValue": ".resource_links_value",
    "Stats": ".stats",
    "TimelineContinuity": ".timeline_continuity",
    "TimelineEntry": ".timeline_entry",
    "TitleItem": ".title_item",
    "TitleItemType": ".title_item_type",
    "TvShow": ".tv_show",
    "UpcomingItem": ".upcoming_item",
    "UpcomingItemType": ".upcoming_item_type",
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
    "BadRequestErrorBody",
    "Character",
    "Health",
    "HealthDatabase",
    "HealthStatus",
    "Link",
    "Movie",
    "Person",
    "PostCreditScene",
    "Problem",
    "ResourceLinks",
    "ResourceLinksValue",
    "Stats",
    "TimelineContinuity",
    "TimelineEntry",
    "TitleItem",
    "TitleItemType",
    "TvShow",
    "UpcomingItem",
    "UpcomingItemType",
]
