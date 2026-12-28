



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BadRequestErrorBody,
        Character,
        Health,
        HealthDatabase,
        HealthStatus,
        Link,
        Movie,
        Person,
        PostCreditScene,
        Problem,
        ResourceLinks,
        ResourceLinksValue,
        Stats,
        TimelineContinuity,
        TimelineEntry,
        TitleItem,
        TitleItemType,
        TvShow,
        UpcomingItem,
        UpcomingItemType,
    )
    from .errors import (
        BadRequestError,
        InternalServerError,
        NotFoundError,
        ServiceUnavailableError,
        TooManyRequestsError,
    )
    from . import (
        characters,
        health,
        movies,
        people,
        post_credit_scenes,
        search,
        stats,
        timeline,
        titles,
        tv_shows,
        upcoming,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .characters import (
        GetApiV1CharactersCharacterIdMoviesResponseItem,
        GetApiV1CharactersCharacterIdTvshowsResponseItem,
        GetApiV1CharactersMovieMovieIdResponseItem,
        GetApiV1CharactersResponse,
        GetApiV1CharactersTvshowTvshowIdResponseItem,
    )
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .health import GetHealthLiveResponse, GetHealthLiveResponseStatus
    from .movies import GetApiV1MoviesResponse
    from .people import (
        GetApiV1PeoplePersonIdCharactersResponseItem,
        GetApiV1PeoplePersonIdTitlesResponseItem,
        GetApiV1PeoplePersonIdTitlesResponseItemType,
        GetApiV1PeopleResponse,
    )
    from .post_credit_scenes import GetApiV1PostCreditScenesResponse
    from .search import (
        GetApiV1SearchRequestType,
        GetApiV1SearchResponse,
        GetApiV1SearchResponseDataItem,
        GetApiV1SearchResponseDataItemType,
    )
    from .titles import GetApiV1TitlesRequestType, GetApiV1TitlesResponse
    from .tv_shows import GetApiV1TvshowsResponse
    from .upcoming import GetApiV1UpcomingRequestType, GetApiV1UpcomingResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "Character": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetApiV1CharactersCharacterIdMoviesResponseItem": ".characters",
    "GetApiV1CharactersCharacterIdTvshowsResponseItem": ".characters",
    "GetApiV1CharactersMovieMovieIdResponseItem": ".characters",
    "GetApiV1CharactersResponse": ".characters",
    "GetApiV1CharactersTvshowTvshowIdResponseItem": ".characters",
    "GetApiV1MoviesResponse": ".movies",
    "GetApiV1PeoplePersonIdCharactersResponseItem": ".people",
    "GetApiV1PeoplePersonIdTitlesResponseItem": ".people",
    "GetApiV1PeoplePersonIdTitlesResponseItemType": ".people",
    "GetApiV1PeopleResponse": ".people",
    "GetApiV1PostCreditScenesResponse": ".post_credit_scenes",
    "GetApiV1SearchRequestType": ".search",
    "GetApiV1SearchResponse": ".search",
    "GetApiV1SearchResponseDataItem": ".search",
    "GetApiV1SearchResponseDataItemType": ".search",
    "GetApiV1TitlesRequestType": ".titles",
    "GetApiV1TitlesResponse": ".titles",
    "GetApiV1TvshowsResponse": ".tv_shows",
    "GetApiV1UpcomingRequestType": ".upcoming",
    "GetApiV1UpcomingResponse": ".upcoming",
    "GetHealthLiveResponse": ".health",
    "GetHealthLiveResponseStatus": ".health",
    "Health": ".types",
    "HealthDatabase": ".types",
    "HealthStatus": ".types",
    "InternalServerError": ".errors",
    "Link": ".types",
    "Movie": ".types",
    "NotFoundError": ".errors",
    "Person": ".types",
    "PostCreditScene": ".types",
    "Problem": ".types",
    "ResourceLinks": ".types",
    "ResourceLinksValue": ".types",
    "ServiceUnavailableError": ".errors",
    "Stats": ".types",
    "TimelineContinuity": ".types",
    "TimelineEntry": ".types",
    "TitleItem": ".types",
    "TitleItemType": ".types",
    "TooManyRequestsError": ".errors",
    "TvShow": ".types",
    "UpcomingItem": ".types",
    "UpcomingItemType": ".types",
    "__version__": ".version",
    "characters": ".characters",
    "health": ".health",
    "movies": ".movies",
    "people": ".people",
    "post_credit_scenes": ".post_credit_scenes",
    "search": ".search",
    "stats": ".stats",
    "timeline": ".timeline",
    "titles": ".titles",
    "tv_shows": ".tv_shows",
    "upcoming": ".upcoming",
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
    "AsyncFernApi",
    "BadRequestError",
    "BadRequestErrorBody",
    "Character",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "GetApiV1CharactersCharacterIdMoviesResponseItem",
    "GetApiV1CharactersCharacterIdTvshowsResponseItem",
    "GetApiV1CharactersMovieMovieIdResponseItem",
    "GetApiV1CharactersResponse",
    "GetApiV1CharactersTvshowTvshowIdResponseItem",
    "GetApiV1MoviesResponse",
    "GetApiV1PeoplePersonIdCharactersResponseItem",
    "GetApiV1PeoplePersonIdTitlesResponseItem",
    "GetApiV1PeoplePersonIdTitlesResponseItemType",
    "GetApiV1PeopleResponse",
    "GetApiV1PostCreditScenesResponse",
    "GetApiV1SearchRequestType",
    "GetApiV1SearchResponse",
    "GetApiV1SearchResponseDataItem",
    "GetApiV1SearchResponseDataItemType",
    "GetApiV1TitlesRequestType",
    "GetApiV1TitlesResponse",
    "GetApiV1TvshowsResponse",
    "GetApiV1UpcomingRequestType",
    "GetApiV1UpcomingResponse",
    "GetHealthLiveResponse",
    "GetHealthLiveResponseStatus",
    "Health",
    "HealthDatabase",
    "HealthStatus",
    "InternalServerError",
    "Link",
    "Movie",
    "NotFoundError",
    "Person",
    "PostCreditScene",
    "Problem",
    "ResourceLinks",
    "ResourceLinksValue",
    "ServiceUnavailableError",
    "Stats",
    "TimelineContinuity",
    "TimelineEntry",
    "TitleItem",
    "TitleItemType",
    "TooManyRequestsError",
    "TvShow",
    "UpcomingItem",
    "UpcomingItemType",
    "__version__",
    "characters",
    "health",
    "movies",
    "people",
    "post_credit_scenes",
    "search",
    "stats",
    "timeline",
    "titles",
    "tv_shows",
    "upcoming",
]
