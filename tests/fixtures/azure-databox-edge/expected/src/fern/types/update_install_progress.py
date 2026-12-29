

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UpdateInstallProgress(UniversalBaseModel):
    """
    Progress details during installation of updates.
    """

    number_of_updates_installed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfUpdatesInstalled"),
        pydantic.Field(alias="numberOfUpdatesInstalled", description="Number of updates installed."),
    ] = None
    """
    Number of updates installed.
    """

    number_of_updates_to_install: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfUpdatesToInstall"),
        pydantic.Field(alias="numberOfUpdatesToInstall", description="Number of updates to install."),
    ] = None
    """
    Number of updates to install.
    """

    percent_complete: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="percentComplete"),
        pydantic.Field(alias="percentComplete", description="Percentage completed."),
    ] = None
    """
    Percentage completed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
