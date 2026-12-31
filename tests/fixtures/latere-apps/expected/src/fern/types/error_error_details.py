

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ErrorErrorDetails(UniversalBaseModel):
    """
    What a developer reads about the refusal. `hint` is on every refusal; the other keys depend on the code, and a code may carry keys this schema does not name.
    """

    action: typing.Optional[str] = pydantic.Field(default=None)
    """
    On `forbidden` and `authorizer_unavailable`, the action that was asked.
    """

    field: typing.Optional[str] = pydantic.Field(default=None)
    """
    On `invalid_request`, the field or parameter that was refused.
    """

    hint: str = pydantic.Field()
    """
    What to do about the refusal.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    On `setting_invalid` and `setting_unsupported`, the setting that was refused.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    A token that narrows the code: why a token was refused on `unauthenticated`, the authorizer's reason on `forbidden` when it gave one, the rule a slug broke on `invalid_slug`, the rule a setting broke on `setting_invalid`.
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    On `app_not_found` and the slug codes, the slug the request named.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
