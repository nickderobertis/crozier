

import typing

from ...types.remove_bank import RemoveBank
from ...types.update_unverified_bank import UpdateUnverifiedBank
from ...types.update_verified_bank import UpdateVerifiedBank

UpdateOrRemoveFundingSourceRequestBody = typing.Union[UpdateUnverifiedBank, UpdateVerifiedBank, RemoveBank]
