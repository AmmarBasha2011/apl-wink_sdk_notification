"""مولّد تلقائياً — مكتبة wink_sdk_notification لـ APL.

مكتبة wink_sdk_notification للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wink_sdk_notification، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WINK_SDK_NOTIFICATION_FUNCS = {
    "وينك_سدك_نوتيفيكاتيون_ابي_ريسبونس_ابي_ريسبونس": "wink_sdk_notification.api_response.ApiResponse",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت": "wink_sdk_notification.api_client.ApiClient",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_استدعاء_ابي": "wink_sdk_notification.api_client.ApiClient.call_api",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_بارام_سيرياليز": "wink_sdk_notification.api_client.ApiClient.param_serialize",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_توبليس": "wink_sdk_notification.api_client.ApiClient.parameters_to_tuples",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_ورل_كويري": "wink_sdk_notification.api_client.ApiClient.parameters_to_url_query",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_جلب_افتراضي": "wink_sdk_notification.api_client.ApiClient.get_default",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_حدّث_بارامس_فور_اوث": "wink_sdk_notification.api_client.ApiClient.update_params_for_auth",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_ديسيرياليز": "wink_sdk_notification.api_client.ApiClient.deserialize",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_ريسبونس_ديسيرياليز": "wink_sdk_notification.api_client.ApiClient.response_deserialize",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_سانيتيز_فور_سيرياليزاتيون": "wink_sdk_notification.api_client.ApiClient.sanitize_for_serialization",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_اكسيبت": "wink_sdk_notification.api_client.ApiClient.select_header_accept",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_كونتينت_نوع": "wink_sdk_notification.api_client.ApiClient.select_header_content_type",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_ضبط_افتراضي": "wink_sdk_notification.api_client.ApiClient.set_default",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_ضبط_افتراضي_هيدير": "wink_sdk_notification.api_client.ApiClient.set_default_header",
    "وينك_سدك_نوتيفيكاتيون_ابي_كلينت_ابي_كلينت_فيليس_باراميتيرس": "wink_sdk_notification.api_client.ApiClient.files_parameters",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي": "wink_sdk_notification.api.notification_api.NotificationApi",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_احذف_نوتيفيكاتيون": "wink_sdk_notification.api.notification_api.NotificationApi.remove_notification",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_احذف_نوتيفيكاتيون_ويث_هتب_معلومات": "wink_sdk_notification.api.notification_api.NotificationApi.remove_notification_with_http_info",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_احذف_نوتيفيكاتيون_ويثاوت_بريلود_كونتينت": "wink_sdk_notification.api.notification_api.NotificationApi.remove_notification_without_preload_content",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيون": "wink_sdk_notification.api.notification_api.NotificationApi.show_notification",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيون_ويث_هتب_معلومات": "wink_sdk_notification.api.notification_api.NotificationApi.show_notification_with_http_info",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيون_ويثاوت_بريلود_كونتينت": "wink_sdk_notification.api.notification_api.NotificationApi.show_notification_without_preload_content",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيونس": "wink_sdk_notification.api.notification_api.NotificationApi.show_notifications",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيونس_ويث_هتب_معلومات": "wink_sdk_notification.api.notification_api.NotificationApi.show_notifications_with_http_info",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_نوتيفيكاتيونس_ويثاوت_بريلود_كونتينت": "wink_sdk_notification.api.notification_api.NotificationApi.show_notifications_without_preload_content",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_ونريد_ميساج_عدد": "wink_sdk_notification.api.notification_api.NotificationApi.show_unread_message_count",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_ونريد_ميساج_عدد_ويث_هتب_معلومات": "wink_sdk_notification.api.notification_api.NotificationApi.show_unread_message_count_with_http_info",
    "وينك_سدك_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_نوتيفيكاتيون_ابي_شو_ونريد_ميساج_عدد_ويثاوت_بريلود_كونتينت": "wink_sdk_notification.api.notification_api.NotificationApi.show_unread_message_count_without_preload_content",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_ريسبونس": "wink_sdk_notification.rest.RESTResponse",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_ريسبونس_اقرأ": "wink_sdk_notification.rest.RESTResponse.read",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_ريسبونس_جيثيدير": "wink_sdk_notification.rest.RESTResponse.getheader",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_ريسبونس_جيثيديرس": "wink_sdk_notification.rest.RESTResponse.getheaders",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_كلينت_وبجيكت": "wink_sdk_notification.rest.RESTClientObject",
    "وينك_سدك_نوتيفيكاتيون_ريست_REST_كلينت_وبجيكت_ريكويست": "wink_sdk_notification.rest.RESTClientObject.request",
    "وينك_سدك_نوتيفيكاتيون_ريست_هل_سوكس_بروكسي_ورل": "wink_sdk_notification.rest.is_socks_proxy_url",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_API_مفتاح_اوث_سيتينج": "wink_sdk_notification.configuration.APIKeyAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_HTTP_سيجناتور_اوث_سيتينج": "wink_sdk_notification.configuration.HTTPSignatureAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_O_اوث_2_اوث_سيتينج": "wink_sdk_notification.configuration.OAuth2AuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_اوث_سيتينجس": "wink_sdk_notification.configuration.AuthSettings",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_باسيك_اوث_سيتينج": "wink_sdk_notification.configuration.BasicAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_بيرير_اوث_سيتينج": "wink_sdk_notification.configuration.BearerAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_بيرير_فورمات_اوث_سيتينج": "wink_sdk_notification.configuration.BearerFormatAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_جينيريك_اوث_سيتينج": "wink_sdk_notification.configuration.GenericAuthSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون": "wink_sdk_notification.configuration.Configuration",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_إلى_ديبوج_ريبورت": "wink_sdk_notification.configuration.Configuration.to_debug_report",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_اوث_سيتينجس": "wink_sdk_notification.configuration.Configuration.auth_settings",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_ابي_مفتاح_ويث_بريفيكس": "wink_sdk_notification.configuration.Configuration.get_api_key_with_prefix",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي": "wink_sdk_notification.configuration.Configuration.get_default",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي_انسخ": "wink_sdk_notification.configuration.Configuration.get_default_copy",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_باسيك_اوث_توكين": "wink_sdk_notification.configuration.Configuration.get_basic_auth_token",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_سيتينجس": "wink_sdk_notification.configuration.Configuration.get_host_settings",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_فروم_سيتينجس": "wink_sdk_notification.configuration.Configuration.get_host_from_settings",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_كونفيجوراتيون_ضبط_افتراضي": "wink_sdk_notification.configuration.Configuration.set_default",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_هوست_سيتينج": "wink_sdk_notification.configuration.HostSetting",
    "وينك_سدك_نوتيفيكاتيون_كونفيجوراتيون_هوست_سيتينج_فاريابل": "wink_sdk_notification.configuration.HostSettingVariable",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات_إلى_جسون": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات_إلى_قاموس": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات_إلى_نص": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات_فروم_جسون": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_احذف_ينتري_ريسبونس_افيليات_احذف_ينتري_ريسبونس_افيليات_فروم_قاموس": "wink_sdk_notification.models.remove_entry_response_affiliate.RemoveEntryResponseAffiliate.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_جسون": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_قاموس": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_نص": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_فروم_جسون": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_فروم_قاموس": "wink_sdk_notification.models.generic_error_message.GenericErrorMessage.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_إلى_جسون": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_إلى_قاموس": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_إلى_نص": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_اكتوال_ينستانك_موست_فاليدات_ونيوف": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.actual_instance_must_validate_oneof",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_فروم_جسون": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيون_400_ريسبونس_شو_نوتيفيكاتيون_400_ريسبونس_فروم_قاموس": "wink_sdk_notification.models.show_notification400_response.ShowNotification400Response.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_إلى_جسون": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_إلى_قاموس": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_إلى_نص": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_اكتوال_ينستانك_موست_فاليدات_ونيوف": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.actual_instance_must_validate_oneof",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_فروم_جسون": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_شو_نوتيفيكاتيونس_400_ريسبونس_شو_نوتيفيكاتيونس_400_ريسبونس_فروم_قاموس": "wink_sdk_notification.models.show_notifications400_response.ShowNotifications400Response.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات_إلى_جسون": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات_إلى_قاموس": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات_إلى_نص": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات_فروم_جسون": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_عدد_ريسبونس_افيليات_عدد_ريسبونس_افيليات_فروم_قاموس": "wink_sdk_notification.models.count_response_affiliate.CountResponseAffiliate.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_إلى_جسون": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_إلى_قاموس": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_إلى_نص": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_ابليكاتيون_فاليدات_ينوم": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.application_validate_enum",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_بريوريتي_فاليدات_ينوم": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.priority_validate_enum",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_ريسيبينت_نوع_فاليدات_ينوم": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.recipient_type_validate_enum",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_فروم_جسون": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_فروم_قاموس": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.from_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_افيليات_نوتيفيكاتيون_افيليات_نوع_فاليدات_ينوم": "wink_sdk_notification.models.notification_affiliate.NotificationAffiliate.type_validate_enum",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات_إلى_جسون": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate.to_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات_إلى_قاموس": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate.to_dict",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات_إلى_نص": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate.to_str",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات_فروم_جسون": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate.from_json",
    "وينك_سدك_نوتيفيكاتيون_موديلس_نوتيفيكاتيون_عرض_افيليات_نوتيفيكاتيون_عرض_افيليات_فروم_قاموس": "wink_sdk_notification.models.notification_view_affiliate.NotificationViewAffiliate.from_dict",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_اتريبوت_خطأ": "wink_sdk_notification.exceptions.ApiAttributeError",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_استثناء": "wink_sdk_notification.exceptions.ApiException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_استثناء_فروم_ريسبونس": "wink_sdk_notification.exceptions.ApiException.from_response",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_قيمة_خطأ": "wink_sdk_notification.exceptions.ApiValueError",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_مفتاح_خطأ": "wink_sdk_notification.exceptions.ApiKeyError",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ابي_نوع_خطأ": "wink_sdk_notification.exceptions.ApiTypeError",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_افتح_ابي_استثناء": "wink_sdk_notification.exceptions.OpenApiException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_باد_ريكويست_استثناء": "wink_sdk_notification.exceptions.BadRequestException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ريندير_مسار": "wink_sdk_notification.exceptions.render_path",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_سيرفيك_استثناء": "wink_sdk_notification.exceptions.ServiceException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_فوربيدين_استثناء": "wink_sdk_notification.exceptions.ForbiddenException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_كونفليكت_استثناء": "wink_sdk_notification.exceptions.ConflictException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_نوت_فاوند_استثناء": "wink_sdk_notification.exceptions.NotFoundException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_وناوثوريزيد_استثناء": "wink_sdk_notification.exceptions.UnauthorizedException",
    "وينك_سدك_نوتيفيكاتيون_يكسيبتيونس_ونبروسيسابل_ينتيتي_استثناء": "wink_sdk_notification.exceptions.UnprocessableEntityException",
}

WINK_SDK_NOTIFICATION_CONSTS = {
}

IMPORT_MODULES = ['wink_sdk_notification', 'wink_sdk_notification.api.notification_api', 'wink_sdk_notification.api_client', 'wink_sdk_notification.api_response', 'wink_sdk_notification.configuration', 'wink_sdk_notification.exceptions', 'wink_sdk_notification.models.count_response_affiliate', 'wink_sdk_notification.models.generic_error_message', 'wink_sdk_notification.models.notification_affiliate', 'wink_sdk_notification.models.notification_view_affiliate', 'wink_sdk_notification.models.remove_entry_response_affiliate', 'wink_sdk_notification.models.show_notification400_response', 'wink_sdk_notification.models.show_notifications400_response', 'wink_sdk_notification.rest']
IMPORT_CHECK = r"(?<![\w.])(?:wink_sdk_notification)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WINK_SDK_NOTIFICATION_HELP = [
    "# wink_sdk_notification - مكتبة wink_sdk_notification للغة APL",
]

_WINK_SDK_NOTIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wink_sdk_notification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WINK_SDK_NOTIFICATION_CONSTS:
        return WINK_SDK_NOTIFICATION_CONSTS[word]
    if word in WINK_SDK_NOTIFICATION_FUNCS:
        return WINK_SDK_NOTIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WINK_SDK_NOTIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WINK_SDK_NOTIFICATION_TOKEN.sub(_wink_sdk_notification_replace, text)
