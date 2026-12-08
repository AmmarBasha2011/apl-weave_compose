"""مولّد تلقائياً — مكتبة weave_compose لـ APL.

مكتبة weave للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية weave، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEAVE_COMPOSE_FUNCS = {
    "ويف_سيرفير_اب_بوست_حمّل": "weave.server.app.post_load",
    "ويف_سيرفير_اب_بوست_كومبوس": "weave.server.app.post_compose",
    "ويف_سيرفير_اب_بوست_كويري": "weave.server.app.post_query",
    "ويف_سيرفير_اب_جلب_ستاتوس": "weave.server.app.get_status",
    "ويف_سيرفير_اب_جلب_سكيلس": "weave.server.app.get_skills",
    "ويف_سيرفير_اب_حمّل_ريسبونس": "weave.server.app.LoadResponse",
    "ويف_سيرفير_اب_حمّل_ريكويست": "weave.server.app.LoadRequest",
    "ويف_سيرفير_اب_ستاتوس_ريسبونس": "weave.server.app.StatusResponse",
    "ويف_سيرفير_اب_سكيل_ريسبونس": "weave.server.app.SkillResponse",
    "ويف_سيرفير_اب_كومبوس_ريسبونس": "weave.server.app.ComposeResponse",
    "ويف_سيرفير_اب_كومبوس_ريكويست": "weave.server.app.ComposeRequest",
    "ويف_سيرفير_اب_كويري_ريكويست": "weave.server.app.QueryRequest",
    "ويف_سيرفير_اب_كويري_نتيجة": "weave.server.app.QueryResult",
    "ويف_كلي_إعداد_حمّل_إعداد": "weave.cli.config.load_config",
    "ويف_كلي_إعداد_ستشيما_اوتبوت_إعداد": "weave.cli.config_schema.OutputConfig",
    "ويف_كلي_إعداد_ستشيما_سكيل_ينتري": "weave.cli.config_schema.SkillEntry",
    "ويف_كلي_إعداد_ستشيما_كومبوسيتيون_إعداد": "weave.cli.config_schema.CompositionConfig",
    "ويف_كلي_إعداد_ستشيما_ويف_إعداد": "weave.cli.config_schema.WeaveConfig",
    "ويف_كلي_سيرف_كوماند_سيرف": "weave.cli.serve_command.serve",
    "ويف_كلي_شغّل_كوماند_شغّل": "weave.cli.run_command.run",
    "ويف_كلي_كويري_كوماند_كويري": "weave.cli.query_command.query",
    "ويف_كلي_مين_امسح": "weave.cli.main.clear",
    "ويف_كلي_مين_حمّل": "weave.cli.main.load",
    "ويف_كلي_مين_ديتيكت": "weave.cli.main.detect",
    "ويف_كلي_مين_ستاتوس": "weave.cli.main.status",
    "ويف_كلي_مين_قائمة_سكيلس": "weave.cli.main.list_skills",
    "ويف_كور_ادابتيرس_أساس_أساس_ادابتير": "weave.core.adapters.base.BaseAdapter",
    "ويف_كور_ادابتيرس_أساس_أساس_ادابتير_حمّل": "weave.core.adapters.base.BaseAdapter.load",
    "ويف_كور_ادابتيرس_أساس_أساس_ادابتير_ديتيكت": "weave.core.adapters.base.BaseAdapter.detect",
    "ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير": "weave.core.adapters.claude_code.ClaudeCodeAdapter",
    "ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير_حمّل": "weave.core.adapters.claude_code.ClaudeCodeAdapter.load",
    "ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير_ديتيكت": "weave.core.adapters.claude_code.ClaudeCodeAdapter.detect",
    "ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير": "weave.core.adapters.codex.CodexAdapter",
    "ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير_حمّل": "weave.core.adapters.codex.CodexAdapter.load",
    "ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير_ديتيكت": "weave.core.adapters.codex.CodexAdapter.detect",
    "ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير": "weave.core.adapters.cursor.CursorAdapter",
    "ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير_حمّل": "weave.core.adapters.cursor.CursorAdapter.load",
    "ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير_ديتيكت": "weave.core.adapters.cursor.CursorAdapter.detect",
    "ويف_كور_ادابتيرس_مانيفيست_ابلي_مانيفيست": "weave.core.adapters.manifest.apply_manifest",
    "ويف_كور_ادابتيرس_مانيفيست_حمّل_مانيفيست": "weave.core.adapters.manifest.load_manifest",
    "ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير": "weave.core.adapters.windsurf.WindsurfAdapter",
    "ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير_حمّل": "weave.core.adapters.windsurf.WindsurfAdapter.load",
    "ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير_ديتيكت": "weave.core.adapters.windsurf.WindsurfAdapter.detect",
    "ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري": "weave.core.persistent_registry.PersistentRegistry",
    "ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري_امسح": "weave.core.persistent_registry.PersistentRegistry.clear",
    "ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري_ريجيستير": "weave.core.persistent_registry.PersistentRegistry.register",
    "ويف_كور_ديتيكتور_ديتيكت_بلاتفورم": "weave.core.detector.detect_platform",
    "ويف_كور_ريجيستري_سكيل_ريجيستري": "weave.core.registry.SkillRegistry",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_امسح": "weave.core.registry.SkillRegistry.clear",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_اسم": "weave.core.registry.SkillRegistry.get_by_name",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_بلاتفورم": "weave.core.registry.SkillRegistry.get_by_platform",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_يد": "weave.core.registry.SkillRegistry.get_by_id",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_كل": "weave.core.registry.SkillRegistry.get_all",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_حمّل_سيسيون": "weave.core.registry.SkillRegistry.load_session",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_ريجيستير": "weave.core.registry.SkillRegistry.register",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_ريسولف_ديبيندينسيس": "weave.core.registry.SkillRegistry.resolve_dependencies",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_ساف_سيسيون": "weave.core.registry.SkillRegistry.save_session",
    "ويف_كور_ريجيستري_سكيل_ريجيستري_عدد": "weave.core.registry.SkillRegistry.count",
    "ويف_كور_ستشيما_سكيل": "weave.core.schema.Skill",
    "ويف_كور_ستشيما_سكيل_إلى_قاموس": "weave.core.schema.Skill.to_dict",
    "ويف_كور_ستشيما_سكيل_فاليدات": "weave.core.schema.Skill.validate",
    "ويف_كور_سيليكتور_ويف_سيليكتور": "weave.core.selector.WeaveSelector",
    "ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت": "weave.core.selector.WeaveSelector.select",
    "ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت_كل": "weave.core.selector.WeaveSelector.select_all",
    "ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت_مانوال": "weave.core.selector.WeaveSelector.select_manual",
    "ويف_كور_كومبوسير_ويف_كومبوسير": "weave.core.composer.WeaveComposer",
    "ويف_كور_كومبوسير_ويف_كومبوسير_ديتيكت_كونفليكتس": "weave.core.composer.WeaveComposer.detect_conflicts",
    "ويف_كور_كومبوسير_ويف_كومبوسير_كومبوس": "weave.core.composer.WeaveComposer.compose",
    "ويف_كور_كومبوسير_ويف_كومبوسير_كومبوس_مينيمال": "weave.core.composer.WeaveComposer.compose_minimal",
    "ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير": "weave.core.embedder.SentenceTransformerEmbedder",
    "ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير_يمبيد": "weave.core.embedder.SentenceTransformerEmbedder.embed",
    "ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير_يمبيد_سكيل": "weave.core.embedder.SentenceTransformerEmbedder.embed_skill",
    "ويف_كور_يمبيدير_كوسين_سيميلاريتي": "weave.core.embedder.cosine_similarity",
}

WEAVE_COMPOSE_CONSTS = {
    "ويف_سيرفير_اب_سيسيون_FILE": "weave.server.app.SESSION_FILE",
    "ويف_كلي_كويري_كوماند_سيسيون_FILE": "weave.cli.query_command.SESSION_FILE",
    "ويف_كلي_مين_سيسيون_FILE": "weave.cli.main.SESSION_FILE",
    "ويف_كور_ادابتيرس_مانيفيست_مانيفيست_فيلينام": "weave.core.adapters.manifest.MANIFEST_FILENAME",
    "ويف_كور_كومبوسير_SKILL_سيباراتور": "weave.core.composer.SKILL_SEPARATOR",
    "ويف_كور_كومبوسير_ويف_كومبوسير_كونفليكت_سيميلاريتي_ثريشولد": "weave.core.composer.WeaveComposer.CONFLICT_SIMILARITY_THRESHOLD",
}

IMPORT_MODULES = ['weave', 'weave.cli.config', 'weave.cli.config_schema', 'weave.cli.main', 'weave.cli.query_command', 'weave.cli.run_command', 'weave.cli.serve_command', 'weave.core.adapters.base', 'weave.core.adapters.claude_code', 'weave.core.adapters.codex', 'weave.core.adapters.cursor', 'weave.core.adapters.manifest', 'weave.core.adapters.windsurf', 'weave.core.composer', 'weave.core.detector', 'weave.core.embedder', 'weave.core.persistent_registry', 'weave.core.registry', 'weave.core.schema', 'weave.core.selector', 'weave.server.app']
IMPORT_CHECK = r"(?<![\w.])(?:weave)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEAVE_COMPOSE_HELP = [
    "# weave_compose - مكتبة weave للغة APL",
]

_WEAVE_COMPOSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _weave_compose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEAVE_COMPOSE_CONSTS:
        return WEAVE_COMPOSE_CONSTS[word]
    if word in WEAVE_COMPOSE_FUNCS:
        return WEAVE_COMPOSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEAVE_COMPOSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEAVE_COMPOSE_TOKEN.sub(_weave_compose_replace, text)
