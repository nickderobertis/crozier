

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloneEnvironment(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    api_key: typing.Optional[str] = None
    project: typing.Optional[int] = pydantic.Field(default=None)
    """
    Changing the project selected will remove all previous Feature States for the previously associated projects Features that are related to this Environment. New default Feature States will be created for the new selected projects Features for this Environment.
    """

    clone_feature_states_async: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If True, the environment will be created immediately, but the feature states will be created asynchronously. Environment will have `is_creating: true` until this process is completed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
