

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Repository(UniversalBaseModel):
    """
    The app's git repository.
    """

    clone_url: str = pydantic.Field()
    """
    The repository by the app's id, which a rename does not change.
    """

    push_url: str = pydantic.Field()
    """
    The repository by its owner and the app's slug, which is where to push. The owner is the handle of the person or the short name of the organization the app was created in, beside their other repositories, or `u-` or `o-` and an id when the token that created the app carried neither. It is fixed when the app is created.
    """

    ssh_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The repository over SSH. Present only on an installation that serves git over SSH.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
