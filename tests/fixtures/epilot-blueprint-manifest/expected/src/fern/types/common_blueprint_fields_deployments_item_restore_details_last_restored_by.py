

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy(UniversalBaseModel):
    """
    Identity of the caller who triggered the most recent restore.
    Stamped when the restore sweep finishes. Used by the FE to show
    who reverted a sync.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name (email or token name) of the restorer.
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User id of the restorer, when triggered by a user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
