

import typing

from .single_asset import SingleAsset

SingleOrMultiAsset = typing.Union[SingleAsset, typing.List[SingleAsset]]
