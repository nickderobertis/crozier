

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogApiKeyUpdatedChangesRequested(UniversalBaseModel):
    """
    The payload used to update the API key.
    """

    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of scopes allowed for the API key, e.g. `["api.model.request"]`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
