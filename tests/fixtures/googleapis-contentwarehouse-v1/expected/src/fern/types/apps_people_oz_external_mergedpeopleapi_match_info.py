

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_match_info_lookup_token_match import (
    AppsPeopleOzExternalMergedpeopleapiMatchInfoLookupTokenMatch,
)


class AppsPeopleOzExternalMergedpeopleapiMatchInfo(UniversalBaseModel):
    """
    Represents the matching information for a field when there is a query.
    """

    match: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMatchInfoLookupTokenMatch]] = pydantic.Field(
        default=None
    )
    """
    The list of matches ordered by most relevant matching for autocomplete coming first.
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    The query token we are matching against.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
