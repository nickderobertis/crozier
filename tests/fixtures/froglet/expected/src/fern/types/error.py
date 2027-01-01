

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Error(UniversalBaseModel):
    """
    Standard error envelope returned on 4xx and 5xx responses.
    """

    error: str = pydantic.Field()
    """
    Human-readable error message.
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional diagnostic context, present on some errors.
    """

    deal_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Echoed deal ID, present when the error is scoped to a specific deal.
    """

    service_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Echoed service ID on publication lifecycle errors.
    """

    revision_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Echoed immutable revision hash on revision-scoped errors.
    """

    lifecycle_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Current lifecycle classification when it explains a conflict.
    """

    remediation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Safe next action when the server can provide one.
    """

    actual_bytes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Observed request size on bounded publication errors.
    """

    max_bytes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Enforced byte limit paired with `actual_bytes`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
