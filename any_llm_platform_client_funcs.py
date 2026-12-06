"""مولّد تلقائياً — مكتبة any_llm_platform_client لـ APL.

مكتبة any_llm_platform_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية any_llm_platform_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANY_LLM_PLATFORM_CLIENT_FUNCS = {
    "أي_لم_بلاتفورم_كلينت_كريبتو_بارس_أي_لم_مفتاح": "any_llm_platform_client.crypto.parse_any_llm_key",
    "أي_لم_بلاتفورم_كلينت_كريبتو_جلب_بوبليك_مفتاح_فروم_بريفات": "any_llm_platform_client.crypto.get_public_key_from_private",
    "أي_لم_بلاتفورم_كلينت_كريبتو_جينيرات_كيبير": "any_llm_platform_client.crypto.generate_keypair",
    "أي_لم_بلاتفورم_كلينت_كريبتو_حمّل_بريفات_مفتاح": "any_llm_platform_client.crypto.load_private_key",
    "أي_لم_بلاتفورم_كلينت_كريبتو_ديكريبت_بيانات": "any_llm_platform_client.crypto.decrypt_data",
    "أي_لم_بلاتفورم_كلينت_كريبتو_فورمات_أي_لم_مفتاح": "any_llm_platform_client.crypto.format_any_llm_key",
    "أي_لم_بلاتفورم_كلينت_كريبتو_مفتاح_كومبونينتس": "any_llm_platform_client.crypto.KeyComponents",
    "أي_لم_بلاتفورم_كلينت_كريبتو_يكستراكت_بوبليك_مفتاح": "any_llm_platform_client.crypto.extract_public_key",
    "أي_لم_بلاتفورم_كلينت_كريبتو_ينكريبت_بيانات": "any_llm_platform_client.crypto.encrypt_data",
    "أي_لم_بلاتفورم_كلينت_كلي_جلب_اوثينتيكاتيد_كلينت": "any_llm_platform_client.cli.get_authenticated_client",
    "أي_لم_بلاتفورم_كلينت_كلي_فورمات_اوتبوت": "any_llm_platform_client.cli.format_output",
    "أي_لم_بلاتفورم_كلينت_كلي_مين": "any_llm_platform_client.cli.main",
    "أي_لم_بلاتفورم_كلينت_كلي_هاندل_خطأ": "any_llm_platform_client.cli.handle_error",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت": "any_llm_platform_client.client.AnyLLMPlatformClient",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_إنشاء_تشالينج": "any_llm_platform_client.client.AnyLLMPlatformClient.create_challenge",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_اجيت_ديكريبتيد_بروفيدير_مفتاح": "any_llm_platform_client.client.AnyLLMPlatformClient.aget_decrypted_provider_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_اجيت_سولفيد_تشالينج": "any_llm_platform_client.client.AnyLLMPlatformClient.aget_solved_challenge",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_اريفريش_اكسيس_توكين": "any_llm_platform_client.client.AnyLLMPlatformClient.arefresh_access_token",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_اريكويست_اكسيس_توكين": "any_llm_platform_client.client.AnyLLMPlatformClient.arequest_access_token",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_افيتش_بروفيدير_مفتاح": "any_llm_platform_client.client.AnyLLMPlatformClient.afetch_provider_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_اكريت_تشالينج": "any_llm_platform_client.client.AnyLLMPlatformClient.acreate_challenge",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_جلب_بوبليك_مفتاح": "any_llm_platform_client.client.AnyLLMPlatformClient.get_public_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_جلب_ديكريبتيد_بروفيدير_مفتاح": "any_llm_platform_client.client.AnyLLMPlatformClient.get_decrypted_provider_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_جلب_سولفيد_تشالينج": "any_llm_platform_client.client.AnyLLMPlatformClient.get_solved_challenge",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_ديكريبت_بروفيدير_مفتاح_قيمة": "any_llm_platform_client.client.AnyLLMPlatformClient.decrypt_provider_key_value",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_ريفريش_اكسيس_توكين": "any_llm_platform_client.client.AnyLLMPlatformClient.refresh_access_token",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_ريكويست_اكسيس_توكين": "any_llm_platform_client.client.AnyLLMPlatformClient.request_access_token",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_سولف_تشالينج": "any_llm_platform_client.client.AnyLLMPlatformClient.solve_challenge",
    "أي_لم_بلاتفورم_كلينت_كلينت_أي_LLM_بلاتفورم_كلينت_فيتش_بروفيدير_مفتاح": "any_llm_platform_client.client.AnyLLMPlatformClient.fetch_provider_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_ديكريبتيد_بروفيدير_مفتاح": "any_llm_platform_client.client.DecryptedProviderKey",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_اوثينتيكاتيون_خطأ": "any_llm_platform_client.client_management.AuthenticationError",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين": "any_llm_platform_client.client_management.ManagementMixin",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_إنشاء_بروجيكت": "any_llm_platform_client.client_management.ManagementMixin.create_project",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_إنشاء_بروجيكت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.create_project_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_إنشاء_بروفيدير_مفتاح_مجمت": "any_llm_platform_client.client_management.ManagementMixin.create_provider_key_mgmt",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_إنشاء_كلينت": "any_llm_platform_client.client_management.ManagementMixin.create_client",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_إنشاء_كلينت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.create_client_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_احذف_بروجيكت": "any_llm_platform_client.client_management.ManagementMixin.delete_project",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_احذف_بروجيكت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.delete_project_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_احذف_بروفيدير_مفتاح_مجمت": "any_llm_platform_client.client_management.ManagementMixin.delete_provider_key_mgmt",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_احذف_كلينت": "any_llm_platform_client.client_management.ManagementMixin.delete_client",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_احذف_كلينت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.delete_client_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_جلب_بروجيكت": "any_llm_platform_client.client_management.ManagementMixin.get_project",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_جلب_بروجيكت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.get_project_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_جلب_كلينت": "any_llm_platform_client.client_management.ManagementMixin.get_client",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_جلب_كلينت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.get_client_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_حدّث_بروجيكت": "any_llm_platform_client.client_management.ManagementMixin.update_project",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_حدّث_بروجيكت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.update_project_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_حدّث_بروفيدير_مفتاح_مجمت": "any_llm_platform_client.client_management.ManagementMixin.update_provider_key_mgmt",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_حدّث_كلينت": "any_llm_platform_client.client_management.ManagementMixin.update_client",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_حدّث_كلينت_بودجيت": "any_llm_platform_client.client_management.ManagementMixin.update_client_budget",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_ضبط_افتراضي_كلينت": "any_llm_platform_client.client_management.ManagementMixin.set_default_client",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_قائمة_بروجيكت_بودجيتس": "any_llm_platform_client.client_management.ManagementMixin.list_project_budgets",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_قائمة_بروجيكتس": "any_llm_platform_client.client_management.ManagementMixin.list_projects",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_قائمة_بروفيدير_مفاتيح": "any_llm_platform_client.client_management.ManagementMixin.list_provider_keys",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_قائمة_كلينت_بودجيتس": "any_llm_platform_client.client_management.ManagementMixin.list_client_budgets",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_قائمة_كلينتس": "any_llm_platform_client.client_management.ManagementMixin.list_clients",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_لوجين": "any_llm_platform_client.client_management.ManagementMixin.login",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_ماناجيمينت_ميكسين_ونارتشيف_بروفيدير_مفتاح": "any_llm_platform_client.client_management.ManagementMixin.unarchive_provider_key",
    "أي_لم_بلاتفورم_كلينت_كلينت_مفتاح_روتاتيون_سوماري": "any_llm_platform_client.client.KeyRotationSummary",
    "أي_لم_بلاتفورم_كلينت_كلينت_مفتاح_روتاتيون_نتيجة": "any_llm_platform_client.client.KeyRotationResult",
    "أي_لم_بلاتفورم_كلينت_يكسيبتيونس_بروفيدير_مفتاح_فيتش_خطأ": "any_llm_platform_client.exceptions.ProviderKeyFetchError",
    "أي_لم_بلاتفورم_كلينت_يكسيبتيونس_تشالينج_كريتيون_خطأ": "any_llm_platform_client.exceptions.ChallengeCreationError",
}

ANY_LLM_PLATFORM_CLIENT_CONSTS = {
    "أي_لم_بلاتفورم_كلينت_كلي_DATE_WIDTH": "any_llm_platform_client.cli.DATE_WIDTH",
    "أي_لم_بلاتفورم_كلينت_كلي_ID_WIDTH_FULL": "any_llm_platform_client.cli.ID_WIDTH_FULL",
    "أي_لم_بلاتفورم_كلينت_كلي_ID_WIDTH_ميديوم": "any_llm_platform_client.cli.ID_WIDTH_MEDIUM",
    "أي_لم_بلاتفورم_كلينت_كلي_ID_WIDTH_نارو": "any_llm_platform_client.cli.ID_WIDTH_NARROW",
    "أي_لم_بلاتفورم_كلينت_كلي_NAME_WIDTH": "any_llm_platform_client.cli.NAME_WIDTH",
    "أي_لم_بلاتفورم_كلينت_كلي_بروجيكت_ID_ديسبلي_طول": "any_llm_platform_client.cli.PROJECT_ID_DISPLAY_LENGTH",
    "أي_لم_بلاتفورم_كلينت_كلي_تيرمينال_WIDTH_WIDE": "any_llm_platform_client.cli.TERMINAL_WIDTH_WIDE",
    "أي_لم_بلاتفورم_كلينت_كلي_تيرمينال_WIDTH_ميديوم": "any_llm_platform_client.cli.TERMINAL_WIDTH_MEDIUM",
    "أي_لم_بلاتفورم_كلينت_كلي_تيرمينال_WIDTH_نارو": "any_llm_platform_client.cli.TERMINAL_WIDTH_NARROW",
    "أي_لم_بلاتفورم_كلينت_كلي_ديسكريبتيون_WIDTH_WIDE": "any_llm_platform_client.cli.DESCRIPTION_WIDTH_WIDE",
    "أي_لم_بلاتفورم_كلينت_كلي_ديسكريبتيون_WIDTH_ميديوم": "any_llm_platform_client.cli.DESCRIPTION_WIDTH_MEDIUM",
    "أي_لم_بلاتفورم_كلينت_كلي_ديسكريبتيون_WIDTH_نارو": "any_llm_platform_client.cli.DESCRIPTION_WIDTH_NARROW",
    "أي_لم_بلاتفورم_كلينت_كلينت_TOKEN_يكسبيري_سافيتي_مارجين_HOURS": "any_llm_platform_client.client.TOKEN_EXPIRY_SAFETY_MARGIN_HOURS",
    "أي_لم_بلاتفورم_كلينت_كلينت_ماناجيمينت_TOKEN_يكسبيري_سافيتي_مارجين_HOURS": "any_llm_platform_client.client_management.TOKEN_EXPIRY_SAFETY_MARGIN_HOURS",
}

IMPORT_MODULES = ['any_llm_platform_client', 'any_llm_platform_client.cli', 'any_llm_platform_client.client', 'any_llm_platform_client.client_management', 'any_llm_platform_client.crypto', 'any_llm_platform_client.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:any_llm_platform_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANY_LLM_PLATFORM_CLIENT_HELP = [
    "# any_llm_platform_client - مكتبة any_llm_platform_client للغة APL",
]

_ANY_LLM_PLATFORM_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _any_llm_platform_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANY_LLM_PLATFORM_CLIENT_CONSTS:
        return ANY_LLM_PLATFORM_CLIENT_CONSTS[word]
    if word in ANY_LLM_PLATFORM_CLIENT_FUNCS:
        return ANY_LLM_PLATFORM_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANY_LLM_PLATFORM_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANY_LLM_PLATFORM_CLIENT_TOKEN.sub(_any_llm_platform_client_replace, text)
