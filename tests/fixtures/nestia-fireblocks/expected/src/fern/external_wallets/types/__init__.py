



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_external_wallets_wallet_id_asset_id_request_body import PostExternalWalletsWalletIdAssetIdRequestBody
    from .post_external_wallets_wallet_id_asset_id_request_body_additional_info import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfo,
    )
    from .post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfo,
    )
    from .post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_aba_account_number import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoAbaAccountNumber,
    )
    from .post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_iban import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoIban,
    )
    from .post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_spei_clabe import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoSpeiClabe,
    )
    from .post_external_wallets_wallet_id_asset_id_request_body_address import (
        PostExternalWalletsWalletIdAssetIdRequestBodyAddress,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "PostExternalWalletsWalletIdAssetIdRequestBody": ".post_external_wallets_wallet_id_asset_id_request_body",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfo": ".post_external_wallets_wallet_id_asset_id_request_body_additional_info",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfo": ".post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoAbaAccountNumber": ".post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_aba_account_number",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoIban": ".post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_iban",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoSpeiClabe": ".post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info_spei_clabe",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAddress": ".post_external_wallets_wallet_id_asset_id_request_body_address",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "PostExternalWalletsWalletIdAssetIdRequestBody",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfo",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfo",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoAbaAccountNumber",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoIban",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoSpeiClabe",
    "PostExternalWalletsWalletIdAssetIdRequestBodyAddress",
]
