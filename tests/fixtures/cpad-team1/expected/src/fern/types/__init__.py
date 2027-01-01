



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .category import Category
    from .category_attributes import CategoryAttributes
    from .category_relationships import CategoryRelationships
    from .category_relationships_parent_category import CategoryRelationshipsParentCategory
    from .category_relationships_parent_category_data import CategoryRelationshipsParentCategoryData
    from .category_relationships_parent_category_links import CategoryRelationshipsParentCategoryLinks
    from .category_relationships_products import CategoryRelationshipsProducts
    from .category_relationships_products_links import CategoryRelationshipsProductsLinks
    from .conflict_error_body import ConflictErrorBody
    from .error import Error
    from .forbidden_operation_error import ForbiddenOperationError
    from .get_cetegory_parent_request_fields import GetCetegoryParentRequestFields
    from .get_cetegory_request_fields import GetCetegoryRequestFields
    from .get_current_user_request_fields import GetCurrentUserRequestFields
    from .get_medium_request_fields import GetMediumRequestFields
    from .get_medium_user_request_fields import GetMediumUserRequestFields
    from .get_order_owner_request_fields import GetOrderOwnerRequestFields
    from .get_order_request_fields import GetOrderRequestFields
    from .get_payment_order_request_fields import GetPaymentOrderRequestFields
    from .get_payment_owner_request_fields import GetPaymentOwnerRequestFields
    from .get_payment_request_fields import GetPaymentRequestFields
    from .get_permissions_request_fields import GetPermissionsRequestFields
    from .get_product_cetegory_request_fields import GetProductCetegoryRequestFields
    from .get_product_request_fields import GetProductRequestFields
    from .get_product_supplier_request_fields import GetProductSupplierRequestFields
    from .get_review_owner_request_fields import GetReviewOwnerRequestFields
    from .get_review_product_request_fields import GetReviewProductRequestFields
    from .get_review_request_fields import GetReviewRequestFields
    from .get_role_request_fields import GetRoleRequestFields
    from .get_supplier_request_fields import GetSupplierRequestFields
    from .get_supplier_user_request_fields import GetSupplierUserRequestFields
    from .get_user_request_fields import GetUserRequestFields
    from .get_user_role_request_fields import GetUserRoleRequestFields
    from .list_categories_request_fields import ListCategoriesRequestFields
    from .list_categories_request_filter import ListCategoriesRequestFilter
    from .list_category_products_request_fields import ListCategoryProductsRequestFields
    from .list_category_products_request_filter import ListCategoryProductsRequestFilter
    from .list_media_request_fields import ListMediaRequestFields
    from .list_media_request_filter import ListMediaRequestFilter
    from .list_order_products_request_fields import ListOrderProductsRequestFields
    from .list_order_products_request_filter import ListOrderProductsRequestFilter
    from .list_orders_request_fields import ListOrdersRequestFields
    from .list_orders_request_filter import ListOrdersRequestFilter
    from .list_payments_request_fields import ListPaymentsRequestFields
    from .list_payments_request_filter import ListPaymentsRequestFilter
    from .list_permissions_request_fields import ListPermissionsRequestFields
    from .list_permissions_request_filter import ListPermissionsRequestFilter
    from .list_product_reviews_request_fields import ListProductReviewsRequestFields
    from .list_product_reviews_request_filter import ListProductReviewsRequestFilter
    from .list_products_request_fields import ListProductsRequestFields
    from .list_products_request_filter import ListProductsRequestFilter
    from .list_reviews_request_fields import ListReviewsRequestFields
    from .list_reviews_request_filter import ListReviewsRequestFilter
    from .list_role_permissions_request_fields import ListRolePermissionsRequestFields
    from .list_role_permissions_request_filter import ListRolePermissionsRequestFilter
    from .list_role_users_request_fields import ListRoleUsersRequestFields
    from .list_role_users_request_filter import ListRoleUsersRequestFilter
    from .list_roles_request_fields import ListRolesRequestFields
    from .list_roles_request_filter import ListRolesRequestFilter
    from .list_supplier_products_request_fields import ListSupplierProductsRequestFields
    from .list_supplier_products_request_filter import ListSupplierProductsRequestFilter
    from .list_supplier_reviews_request_fields import ListSupplierReviewsRequestFields
    from .list_supplier_reviews_request_filter import ListSupplierReviewsRequestFilter
    from .list_supplier_sales_request_fields import ListSupplierSalesRequestFields
    from .list_supplier_sales_request_filter import ListSupplierSalesRequestFilter
    from .list_suppliers_request_fields import ListSuppliersRequestFields
    from .list_suppliers_request_filter import ListSuppliersRequestFilter
    from .list_user_media_request_fields import ListUserMediaRequestFields
    from .list_user_media_request_filter import ListUserMediaRequestFilter
    from .list_user_orders_request_fields import ListUserOrdersRequestFields
    from .list_user_orders_request_filter import ListUserOrdersRequestFilter
    from .list_user_payments_request_fields import ListUserPaymentsRequestFields
    from .list_user_payments_request_filter import ListUserPaymentsRequestFilter
    from .list_user_reviews_request_fields import ListUserReviewsRequestFields
    from .list_user_reviews_request_filter import ListUserReviewsRequestFilter
    from .list_users_request_fields import ListUsersRequestFields
    from .list_users_request_filter import ListUsersRequestFilter
    from .medium import Medium
    from .medium_attributes import MediumAttributes
    from .medium_attributes_media_type import MediumAttributesMediaType
    from .medium_relationships import MediumRelationships
    from .medium_relationships_owner import MediumRelationshipsOwner
    from .medium_relationships_owner_data import MediumRelationshipsOwnerData
    from .medium_relationships_owner_links import MediumRelationshipsOwnerLinks
    from .order import Order
    from .order_attributes import OrderAttributes
    from .order_attributes_order_products_item import OrderAttributesOrderProductsItem
    from .order_attributes_status import OrderAttributesStatus
    from .order_relationships import OrderRelationships
    from .order_relationships_owner import OrderRelationshipsOwner
    from .order_relationships_owner_data import OrderRelationshipsOwnerData
    from .order_relationships_owner_links import OrderRelationshipsOwnerLinks
    from .order_relationships_products import OrderRelationshipsProducts
    from .order_relationships_products_data_item import OrderRelationshipsProductsDataItem
    from .order_relationships_products_links import OrderRelationshipsProductsLinks
    from .page_out_of_bounds_error import PageOutOfBoundsError
    from .pagination import Pagination
    from .pagination_links import PaginationLinks
    from .payment import Payment
    from .payment_attributes import PaymentAttributes
    from .payment_relationships import PaymentRelationships
    from .payment_relationships_order import PaymentRelationshipsOrder
    from .payment_relationships_order_links import PaymentRelationshipsOrderLinks
    from .payment_relationships_payer import PaymentRelationshipsPayer
    from .payment_relationships_payer_links import PaymentRelationshipsPayerLinks
    from .permission import Permission
    from .permission_attributes import PermissionAttributes
    from .product import Product
    from .product_attributes import ProductAttributes
    from .product_relationships import ProductRelationships
    from .product_relationships_category import ProductRelationshipsCategory
    from .product_relationships_category_links import ProductRelationshipsCategoryLinks
    from .product_relationships_reviews import ProductRelationshipsReviews
    from .product_relationships_reviews_links import ProductRelationshipsReviewsLinks
    from .product_relationships_supplier import ProductRelationshipsSupplier
    from .product_relationships_supplier_data import ProductRelationshipsSupplierData
    from .product_relationships_supplier_links import ProductRelationshipsSupplierLinks
    from .resource_not_found_error import ResourceNotFoundError
    from .review import Review
    from .review_attributes import ReviewAttributes
    from .review_relationships import ReviewRelationships
    from .review_relationships_owner import ReviewRelationshipsOwner
    from .review_relationships_owner_data import ReviewRelationshipsOwnerData
    from .review_relationships_owner_links import ReviewRelationshipsOwnerLinks
    from .review_relationships_product import ReviewRelationshipsProduct
    from .review_relationships_product_data import ReviewRelationshipsProductData
    from .review_relationships_product_links import ReviewRelationshipsProductLinks
    from .role import Role
    from .role_attributes import RoleAttributes
    from .role_relationships import RoleRelationships
    from .role_relationships_permissions import RoleRelationshipsPermissions
    from .role_relationships_permissions_links import RoleRelationshipsPermissionsLinks
    from .role_relationships_users import RoleRelationshipsUsers
    from .role_relationships_users_links import RoleRelationshipsUsersLinks
    from .sale import Sale
    from .sale_attributes import SaleAttributes
    from .supplier import Supplier
    from .supplier_attributes import SupplierAttributes
    from .supplier_relationships import SupplierRelationships
    from .supplier_relationships_products import SupplierRelationshipsProducts
    from .supplier_relationships_products_links import SupplierRelationshipsProductsLinks
    from .supplier_relationships_reviews import SupplierRelationshipsReviews
    from .supplier_relationships_reviews_links import SupplierRelationshipsReviewsLinks
    from .supplier_relationships_sales import SupplierRelationshipsSales
    from .supplier_relationships_sales_links import SupplierRelationshipsSalesLinks
    from .supplier_relationships_user import SupplierRelationshipsUser
    from .supplier_relationships_user_links import SupplierRelationshipsUserLinks
    from .unsupported_media_type_error_body import UnsupportedMediaTypeErrorBody
    from .unsupported_media_type_error_body_meta import UnsupportedMediaTypeErrorBodyMeta
    from .user import User
    from .user_attributes import UserAttributes
    from .user_relationships import UserRelationships
    from .user_relationships_media import UserRelationshipsMedia
    from .user_relationships_media_links import UserRelationshipsMediaLinks
    from .user_relationships_orders import UserRelationshipsOrders
    from .user_relationships_orders_links import UserRelationshipsOrdersLinks
    from .user_relationships_payments import UserRelationshipsPayments
    from .user_relationships_payments_links import UserRelationshipsPaymentsLinks
    from .user_relationships_reviews import UserRelationshipsReviews
    from .user_relationships_reviews_links import UserRelationshipsReviewsLinks
    from .user_relationships_role import UserRelationshipsRole
    from .user_relationships_role_data import UserRelationshipsRoleData
    from .user_relationships_role_links import UserRelationshipsRoleLinks
    from .validation_error import ValidationError
    from .validation_error_source import ValidationErrorSource
_dynamic_imports: typing.Dict[str, str] = {
    "Category": ".category",
    "CategoryAttributes": ".category_attributes",
    "CategoryRelationships": ".category_relationships",
    "CategoryRelationshipsParentCategory": ".category_relationships_parent_category",
    "CategoryRelationshipsParentCategoryData": ".category_relationships_parent_category_data",
    "CategoryRelationshipsParentCategoryLinks": ".category_relationships_parent_category_links",
    "CategoryRelationshipsProducts": ".category_relationships_products",
    "CategoryRelationshipsProductsLinks": ".category_relationships_products_links",
    "ConflictErrorBody": ".conflict_error_body",
    "Error": ".error",
    "ForbiddenOperationError": ".forbidden_operation_error",
    "GetCetegoryParentRequestFields": ".get_cetegory_parent_request_fields",
    "GetCetegoryRequestFields": ".get_cetegory_request_fields",
    "GetCurrentUserRequestFields": ".get_current_user_request_fields",
    "GetMediumRequestFields": ".get_medium_request_fields",
    "GetMediumUserRequestFields": ".get_medium_user_request_fields",
    "GetOrderOwnerRequestFields": ".get_order_owner_request_fields",
    "GetOrderRequestFields": ".get_order_request_fields",
    "GetPaymentOrderRequestFields": ".get_payment_order_request_fields",
    "GetPaymentOwnerRequestFields": ".get_payment_owner_request_fields",
    "GetPaymentRequestFields": ".get_payment_request_fields",
    "GetPermissionsRequestFields": ".get_permissions_request_fields",
    "GetProductCetegoryRequestFields": ".get_product_cetegory_request_fields",
    "GetProductRequestFields": ".get_product_request_fields",
    "GetProductSupplierRequestFields": ".get_product_supplier_request_fields",
    "GetReviewOwnerRequestFields": ".get_review_owner_request_fields",
    "GetReviewProductRequestFields": ".get_review_product_request_fields",
    "GetReviewRequestFields": ".get_review_request_fields",
    "GetRoleRequestFields": ".get_role_request_fields",
    "GetSupplierRequestFields": ".get_supplier_request_fields",
    "GetSupplierUserRequestFields": ".get_supplier_user_request_fields",
    "GetUserRequestFields": ".get_user_request_fields",
    "GetUserRoleRequestFields": ".get_user_role_request_fields",
    "ListCategoriesRequestFields": ".list_categories_request_fields",
    "ListCategoriesRequestFilter": ".list_categories_request_filter",
    "ListCategoryProductsRequestFields": ".list_category_products_request_fields",
    "ListCategoryProductsRequestFilter": ".list_category_products_request_filter",
    "ListMediaRequestFields": ".list_media_request_fields",
    "ListMediaRequestFilter": ".list_media_request_filter",
    "ListOrderProductsRequestFields": ".list_order_products_request_fields",
    "ListOrderProductsRequestFilter": ".list_order_products_request_filter",
    "ListOrdersRequestFields": ".list_orders_request_fields",
    "ListOrdersRequestFilter": ".list_orders_request_filter",
    "ListPaymentsRequestFields": ".list_payments_request_fields",
    "ListPaymentsRequestFilter": ".list_payments_request_filter",
    "ListPermissionsRequestFields": ".list_permissions_request_fields",
    "ListPermissionsRequestFilter": ".list_permissions_request_filter",
    "ListProductReviewsRequestFields": ".list_product_reviews_request_fields",
    "ListProductReviewsRequestFilter": ".list_product_reviews_request_filter",
    "ListProductsRequestFields": ".list_products_request_fields",
    "ListProductsRequestFilter": ".list_products_request_filter",
    "ListReviewsRequestFields": ".list_reviews_request_fields",
    "ListReviewsRequestFilter": ".list_reviews_request_filter",
    "ListRolePermissionsRequestFields": ".list_role_permissions_request_fields",
    "ListRolePermissionsRequestFilter": ".list_role_permissions_request_filter",
    "ListRoleUsersRequestFields": ".list_role_users_request_fields",
    "ListRoleUsersRequestFilter": ".list_role_users_request_filter",
    "ListRolesRequestFields": ".list_roles_request_fields",
    "ListRolesRequestFilter": ".list_roles_request_filter",
    "ListSupplierProductsRequestFields": ".list_supplier_products_request_fields",
    "ListSupplierProductsRequestFilter": ".list_supplier_products_request_filter",
    "ListSupplierReviewsRequestFields": ".list_supplier_reviews_request_fields",
    "ListSupplierReviewsRequestFilter": ".list_supplier_reviews_request_filter",
    "ListSupplierSalesRequestFields": ".list_supplier_sales_request_fields",
    "ListSupplierSalesRequestFilter": ".list_supplier_sales_request_filter",
    "ListSuppliersRequestFields": ".list_suppliers_request_fields",
    "ListSuppliersRequestFilter": ".list_suppliers_request_filter",
    "ListUserMediaRequestFields": ".list_user_media_request_fields",
    "ListUserMediaRequestFilter": ".list_user_media_request_filter",
    "ListUserOrdersRequestFields": ".list_user_orders_request_fields",
    "ListUserOrdersRequestFilter": ".list_user_orders_request_filter",
    "ListUserPaymentsRequestFields": ".list_user_payments_request_fields",
    "ListUserPaymentsRequestFilter": ".list_user_payments_request_filter",
    "ListUserReviewsRequestFields": ".list_user_reviews_request_fields",
    "ListUserReviewsRequestFilter": ".list_user_reviews_request_filter",
    "ListUsersRequestFields": ".list_users_request_fields",
    "ListUsersRequestFilter": ".list_users_request_filter",
    "Medium": ".medium",
    "MediumAttributes": ".medium_attributes",
    "MediumAttributesMediaType": ".medium_attributes_media_type",
    "MediumRelationships": ".medium_relationships",
    "MediumRelationshipsOwner": ".medium_relationships_owner",
    "MediumRelationshipsOwnerData": ".medium_relationships_owner_data",
    "MediumRelationshipsOwnerLinks": ".medium_relationships_owner_links",
    "Order": ".order",
    "OrderAttributes": ".order_attributes",
    "OrderAttributesOrderProductsItem": ".order_attributes_order_products_item",
    "OrderAttributesStatus": ".order_attributes_status",
    "OrderRelationships": ".order_relationships",
    "OrderRelationshipsOwner": ".order_relationships_owner",
    "OrderRelationshipsOwnerData": ".order_relationships_owner_data",
    "OrderRelationshipsOwnerLinks": ".order_relationships_owner_links",
    "OrderRelationshipsProducts": ".order_relationships_products",
    "OrderRelationshipsProductsDataItem": ".order_relationships_products_data_item",
    "OrderRelationshipsProductsLinks": ".order_relationships_products_links",
    "PageOutOfBoundsError": ".page_out_of_bounds_error",
    "Pagination": ".pagination",
    "PaginationLinks": ".pagination_links",
    "Payment": ".payment",
    "PaymentAttributes": ".payment_attributes",
    "PaymentRelationships": ".payment_relationships",
    "PaymentRelationshipsOrder": ".payment_relationships_order",
    "PaymentRelationshipsOrderLinks": ".payment_relationships_order_links",
    "PaymentRelationshipsPayer": ".payment_relationships_payer",
    "PaymentRelationshipsPayerLinks": ".payment_relationships_payer_links",
    "Permission": ".permission",
    "PermissionAttributes": ".permission_attributes",
    "Product": ".product",
    "ProductAttributes": ".product_attributes",
    "ProductRelationships": ".product_relationships",
    "ProductRelationshipsCategory": ".product_relationships_category",
    "ProductRelationshipsCategoryLinks": ".product_relationships_category_links",
    "ProductRelationshipsReviews": ".product_relationships_reviews",
    "ProductRelationshipsReviewsLinks": ".product_relationships_reviews_links",
    "ProductRelationshipsSupplier": ".product_relationships_supplier",
    "ProductRelationshipsSupplierData": ".product_relationships_supplier_data",
    "ProductRelationshipsSupplierLinks": ".product_relationships_supplier_links",
    "ResourceNotFoundError": ".resource_not_found_error",
    "Review": ".review",
    "ReviewAttributes": ".review_attributes",
    "ReviewRelationships": ".review_relationships",
    "ReviewRelationshipsOwner": ".review_relationships_owner",
    "ReviewRelationshipsOwnerData": ".review_relationships_owner_data",
    "ReviewRelationshipsOwnerLinks": ".review_relationships_owner_links",
    "ReviewRelationshipsProduct": ".review_relationships_product",
    "ReviewRelationshipsProductData": ".review_relationships_product_data",
    "ReviewRelationshipsProductLinks": ".review_relationships_product_links",
    "Role": ".role",
    "RoleAttributes": ".role_attributes",
    "RoleRelationships": ".role_relationships",
    "RoleRelationshipsPermissions": ".role_relationships_permissions",
    "RoleRelationshipsPermissionsLinks": ".role_relationships_permissions_links",
    "RoleRelationshipsUsers": ".role_relationships_users",
    "RoleRelationshipsUsersLinks": ".role_relationships_users_links",
    "Sale": ".sale",
    "SaleAttributes": ".sale_attributes",
    "Supplier": ".supplier",
    "SupplierAttributes": ".supplier_attributes",
    "SupplierRelationships": ".supplier_relationships",
    "SupplierRelationshipsProducts": ".supplier_relationships_products",
    "SupplierRelationshipsProductsLinks": ".supplier_relationships_products_links",
    "SupplierRelationshipsReviews": ".supplier_relationships_reviews",
    "SupplierRelationshipsReviewsLinks": ".supplier_relationships_reviews_links",
    "SupplierRelationshipsSales": ".supplier_relationships_sales",
    "SupplierRelationshipsSalesLinks": ".supplier_relationships_sales_links",
    "SupplierRelationshipsUser": ".supplier_relationships_user",
    "SupplierRelationshipsUserLinks": ".supplier_relationships_user_links",
    "UnsupportedMediaTypeErrorBody": ".unsupported_media_type_error_body",
    "UnsupportedMediaTypeErrorBodyMeta": ".unsupported_media_type_error_body_meta",
    "User": ".user",
    "UserAttributes": ".user_attributes",
    "UserRelationships": ".user_relationships",
    "UserRelationshipsMedia": ".user_relationships_media",
    "UserRelationshipsMediaLinks": ".user_relationships_media_links",
    "UserRelationshipsOrders": ".user_relationships_orders",
    "UserRelationshipsOrdersLinks": ".user_relationships_orders_links",
    "UserRelationshipsPayments": ".user_relationships_payments",
    "UserRelationshipsPaymentsLinks": ".user_relationships_payments_links",
    "UserRelationshipsReviews": ".user_relationships_reviews",
    "UserRelationshipsReviewsLinks": ".user_relationships_reviews_links",
    "UserRelationshipsRole": ".user_relationships_role",
    "UserRelationshipsRoleData": ".user_relationships_role_data",
    "UserRelationshipsRoleLinks": ".user_relationships_role_links",
    "ValidationError": ".validation_error",
    "ValidationErrorSource": ".validation_error_source",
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
    "Category",
    "CategoryAttributes",
    "CategoryRelationships",
    "CategoryRelationshipsParentCategory",
    "CategoryRelationshipsParentCategoryData",
    "CategoryRelationshipsParentCategoryLinks",
    "CategoryRelationshipsProducts",
    "CategoryRelationshipsProductsLinks",
    "ConflictErrorBody",
    "Error",
    "ForbiddenOperationError",
    "GetCetegoryParentRequestFields",
    "GetCetegoryRequestFields",
    "GetCurrentUserRequestFields",
    "GetMediumRequestFields",
    "GetMediumUserRequestFields",
    "GetOrderOwnerRequestFields",
    "GetOrderRequestFields",
    "GetPaymentOrderRequestFields",
    "GetPaymentOwnerRequestFields",
    "GetPaymentRequestFields",
    "GetPermissionsRequestFields",
    "GetProductCetegoryRequestFields",
    "GetProductRequestFields",
    "GetProductSupplierRequestFields",
    "GetReviewOwnerRequestFields",
    "GetReviewProductRequestFields",
    "GetReviewRequestFields",
    "GetRoleRequestFields",
    "GetSupplierRequestFields",
    "GetSupplierUserRequestFields",
    "GetUserRequestFields",
    "GetUserRoleRequestFields",
    "ListCategoriesRequestFields",
    "ListCategoriesRequestFilter",
    "ListCategoryProductsRequestFields",
    "ListCategoryProductsRequestFilter",
    "ListMediaRequestFields",
    "ListMediaRequestFilter",
    "ListOrderProductsRequestFields",
    "ListOrderProductsRequestFilter",
    "ListOrdersRequestFields",
    "ListOrdersRequestFilter",
    "ListPaymentsRequestFields",
    "ListPaymentsRequestFilter",
    "ListPermissionsRequestFields",
    "ListPermissionsRequestFilter",
    "ListProductReviewsRequestFields",
    "ListProductReviewsRequestFilter",
    "ListProductsRequestFields",
    "ListProductsRequestFilter",
    "ListReviewsRequestFields",
    "ListReviewsRequestFilter",
    "ListRolePermissionsRequestFields",
    "ListRolePermissionsRequestFilter",
    "ListRoleUsersRequestFields",
    "ListRoleUsersRequestFilter",
    "ListRolesRequestFields",
    "ListRolesRequestFilter",
    "ListSupplierProductsRequestFields",
    "ListSupplierProductsRequestFilter",
    "ListSupplierReviewsRequestFields",
    "ListSupplierReviewsRequestFilter",
    "ListSupplierSalesRequestFields",
    "ListSupplierSalesRequestFilter",
    "ListSuppliersRequestFields",
    "ListSuppliersRequestFilter",
    "ListUserMediaRequestFields",
    "ListUserMediaRequestFilter",
    "ListUserOrdersRequestFields",
    "ListUserOrdersRequestFilter",
    "ListUserPaymentsRequestFields",
    "ListUserPaymentsRequestFilter",
    "ListUserReviewsRequestFields",
    "ListUserReviewsRequestFilter",
    "ListUsersRequestFields",
    "ListUsersRequestFilter",
    "Medium",
    "MediumAttributes",
    "MediumAttributesMediaType",
    "MediumRelationships",
    "MediumRelationshipsOwner",
    "MediumRelationshipsOwnerData",
    "MediumRelationshipsOwnerLinks",
    "Order",
    "OrderAttributes",
    "OrderAttributesOrderProductsItem",
    "OrderAttributesStatus",
    "OrderRelationships",
    "OrderRelationshipsOwner",
    "OrderRelationshipsOwnerData",
    "OrderRelationshipsOwnerLinks",
    "OrderRelationshipsProducts",
    "OrderRelationshipsProductsDataItem",
    "OrderRelationshipsProductsLinks",
    "PageOutOfBoundsError",
    "Pagination",
    "PaginationLinks",
    "Payment",
    "PaymentAttributes",
    "PaymentRelationships",
    "PaymentRelationshipsOrder",
    "PaymentRelationshipsOrderLinks",
    "PaymentRelationshipsPayer",
    "PaymentRelationshipsPayerLinks",
    "Permission",
    "PermissionAttributes",
    "Product",
    "ProductAttributes",
    "ProductRelationships",
    "ProductRelationshipsCategory",
    "ProductRelationshipsCategoryLinks",
    "ProductRelationshipsReviews",
    "ProductRelationshipsReviewsLinks",
    "ProductRelationshipsSupplier",
    "ProductRelationshipsSupplierData",
    "ProductRelationshipsSupplierLinks",
    "ResourceNotFoundError",
    "Review",
    "ReviewAttributes",
    "ReviewRelationships",
    "ReviewRelationshipsOwner",
    "ReviewRelationshipsOwnerData",
    "ReviewRelationshipsOwnerLinks",
    "ReviewRelationshipsProduct",
    "ReviewRelationshipsProductData",
    "ReviewRelationshipsProductLinks",
    "Role",
    "RoleAttributes",
    "RoleRelationships",
    "RoleRelationshipsPermissions",
    "RoleRelationshipsPermissionsLinks",
    "RoleRelationshipsUsers",
    "RoleRelationshipsUsersLinks",
    "Sale",
    "SaleAttributes",
    "Supplier",
    "SupplierAttributes",
    "SupplierRelationships",
    "SupplierRelationshipsProducts",
    "SupplierRelationshipsProductsLinks",
    "SupplierRelationshipsReviews",
    "SupplierRelationshipsReviewsLinks",
    "SupplierRelationshipsSales",
    "SupplierRelationshipsSalesLinks",
    "SupplierRelationshipsUser",
    "SupplierRelationshipsUserLinks",
    "UnsupportedMediaTypeErrorBody",
    "UnsupportedMediaTypeErrorBodyMeta",
    "User",
    "UserAttributes",
    "UserRelationships",
    "UserRelationshipsMedia",
    "UserRelationshipsMediaLinks",
    "UserRelationshipsOrders",
    "UserRelationshipsOrdersLinks",
    "UserRelationshipsPayments",
    "UserRelationshipsPaymentsLinks",
    "UserRelationshipsReviews",
    "UserRelationshipsReviewsLinks",
    "UserRelationshipsRole",
    "UserRelationshipsRoleData",
    "UserRelationshipsRoleLinks",
    "ValidationError",
    "ValidationErrorSource",
]
