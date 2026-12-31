

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BlueprintInstallationJobOptions(UniversalBaseModel):
    resources_to_ignore: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of resource addresses to ignore changes for. When a resource is marked as create, it will be ignored and not created.
    """

    sync_notes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When `true`, the source blueprint's `notes` overwrite the destination
    blueprint's `notes`. Defaults to `false`, which leaves the
    destination's notes untouched.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
