

import typing

from .xb_settlement_crypto_asset import XbSettlementCryptoAsset
from .xb_settlement_fiat_asset import XbSettlementFiatAsset

XbSettlementAssetId = typing.Union[XbSettlementFiatAsset, XbSettlementCryptoAsset]
