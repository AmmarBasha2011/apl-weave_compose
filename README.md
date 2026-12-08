# مكتبة weave_compose للغة APL

مكتبة weave للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `weave`.

## التثبيت

```
عمار مكتبة تحميل weave_compose
```

أو من داخل مشروعك:

```apl
استورد weave
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `weave`، فلازم تكون متسطبة:

```
pip install weave-compose
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 73، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويف_سيرفير_اب_بوست_حمّل` | `weave.server.app.post_load` | دالة |
| `ويف_سيرفير_اب_بوست_كومبوس` | `weave.server.app.post_compose` | دالة |
| `ويف_سيرفير_اب_بوست_كويري` | `weave.server.app.post_query` | دالة |
| `ويف_سيرفير_اب_جلب_ستاتوس` | `weave.server.app.get_status` | دالة |
| `ويف_سيرفير_اب_جلب_سكيلس` | `weave.server.app.get_skills` | دالة |
| `ويف_سيرفير_اب_حمّل_ريسبونس` | `weave.server.app.LoadResponse` | دالة |
| `ويف_سيرفير_اب_حمّل_ريكويست` | `weave.server.app.LoadRequest` | دالة |
| `ويف_سيرفير_اب_ستاتوس_ريسبونس` | `weave.server.app.StatusResponse` | دالة |
| `ويف_سيرفير_اب_سكيل_ريسبونس` | `weave.server.app.SkillResponse` | دالة |
| `ويف_سيرفير_اب_كومبوس_ريسبونس` | `weave.server.app.ComposeResponse` | دالة |
| `ويف_سيرفير_اب_كومبوس_ريكويست` | `weave.server.app.ComposeRequest` | دالة |
| `ويف_سيرفير_اب_كويري_ريكويست` | `weave.server.app.QueryRequest` | دالة |
| `ويف_سيرفير_اب_كويري_نتيجة` | `weave.server.app.QueryResult` | دالة |
| `ويف_كلي_إعداد_حمّل_إعداد` | `weave.cli.config.load_config` | دالة |
| `ويف_كلي_إعداد_ستشيما_اوتبوت_إعداد` | `weave.cli.config_schema.OutputConfig` | دالة |
| `ويف_كلي_إعداد_ستشيما_سكيل_ينتري` | `weave.cli.config_schema.SkillEntry` | دالة |
| `ويف_كلي_إعداد_ستشيما_كومبوسيتيون_إعداد` | `weave.cli.config_schema.CompositionConfig` | دالة |
| `ويف_كلي_إعداد_ستشيما_ويف_إعداد` | `weave.cli.config_schema.WeaveConfig` | دالة |
| `ويف_كلي_سيرف_كوماند_سيرف` | `weave.cli.serve_command.serve` | دالة |
| `ويف_كلي_شغّل_كوماند_شغّل` | `weave.cli.run_command.run` | دالة |
| `ويف_كلي_كويري_كوماند_كويري` | `weave.cli.query_command.query` | دالة |
| `ويف_كلي_مين_امسح` | `weave.cli.main.clear` | دالة |
| `ويف_كلي_مين_حمّل` | `weave.cli.main.load` | دالة |
| `ويف_كلي_مين_ديتيكت` | `weave.cli.main.detect` | دالة |
| `ويف_كلي_مين_ستاتوس` | `weave.cli.main.status` | دالة |
| `ويف_كلي_مين_قائمة_سكيلس` | `weave.cli.main.list_skills` | دالة |
| `ويف_كور_ادابتيرس_أساس_أساس_ادابتير` | `weave.core.adapters.base.BaseAdapter` | دالة |
| `ويف_كور_ادابتيرس_أساس_أساس_ادابتير_حمّل` | `weave.core.adapters.base.BaseAdapter.load` | دالة |
| `ويف_كور_ادابتيرس_أساس_أساس_ادابتير_ديتيكت` | `weave.core.adapters.base.BaseAdapter.detect` | دالة |
| `ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير` | `weave.core.adapters.claude_code.ClaudeCodeAdapter` | دالة |
| `ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير_حمّل` | `weave.core.adapters.claude_code.ClaudeCodeAdapter.load` | دالة |
| `ويف_كور_ادابتيرس_كلاود_كود_كلاود_كود_ادابتير_ديتيكت` | `weave.core.adapters.claude_code.ClaudeCodeAdapter.detect` | دالة |
| `ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير` | `weave.core.adapters.codex.CodexAdapter` | دالة |
| `ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير_حمّل` | `weave.core.adapters.codex.CodexAdapter.load` | دالة |
| `ويف_كور_ادابتيرس_كوديكس_كوديكس_ادابتير_ديتيكت` | `weave.core.adapters.codex.CodexAdapter.detect` | دالة |
| `ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير` | `weave.core.adapters.cursor.CursorAdapter` | دالة |
| `ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير_حمّل` | `weave.core.adapters.cursor.CursorAdapter.load` | دالة |
| `ويف_كور_ادابتيرس_كورسور_كورسور_ادابتير_ديتيكت` | `weave.core.adapters.cursor.CursorAdapter.detect` | دالة |
| `ويف_كور_ادابتيرس_مانيفيست_ابلي_مانيفيست` | `weave.core.adapters.manifest.apply_manifest` | دالة |
| `ويف_كور_ادابتيرس_مانيفيست_حمّل_مانيفيست` | `weave.core.adapters.manifest.load_manifest` | دالة |
| `ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير` | `weave.core.adapters.windsurf.WindsurfAdapter` | دالة |
| `ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير_حمّل` | `weave.core.adapters.windsurf.WindsurfAdapter.load` | دالة |
| `ويف_كور_ادابتيرس_ويندسورف_ويندسورف_ادابتير_ديتيكت` | `weave.core.adapters.windsurf.WindsurfAdapter.detect` | دالة |
| `ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري` | `weave.core.persistent_registry.PersistentRegistry` | دالة |
| `ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري_امسح` | `weave.core.persistent_registry.PersistentRegistry.clear` | دالة |
| `ويف_كور_بيرسيستينت_ريجيستري_بيرسيستينت_ريجيستري_ريجيستير` | `weave.core.persistent_registry.PersistentRegistry.register` | دالة |
| `ويف_كور_ديتيكتور_ديتيكت_بلاتفورم` | `weave.core.detector.detect_platform` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري` | `weave.core.registry.SkillRegistry` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_امسح` | `weave.core.registry.SkillRegistry.clear` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_اسم` | `weave.core.registry.SkillRegistry.get_by_name` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_بلاتفورم` | `weave.core.registry.SkillRegistry.get_by_platform` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_حسب_يد` | `weave.core.registry.SkillRegistry.get_by_id` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_جلب_كل` | `weave.core.registry.SkillRegistry.get_all` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_حمّل_سيسيون` | `weave.core.registry.SkillRegistry.load_session` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_ريجيستير` | `weave.core.registry.SkillRegistry.register` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_ريسولف_ديبيندينسيس` | `weave.core.registry.SkillRegistry.resolve_dependencies` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_ساف_سيسيون` | `weave.core.registry.SkillRegistry.save_session` | دالة |
| `ويف_كور_ريجيستري_سكيل_ريجيستري_عدد` | `weave.core.registry.SkillRegistry.count` | دالة |
| `ويف_كور_ستشيما_سكيل` | `weave.core.schema.Skill` | دالة |
| `ويف_كور_ستشيما_سكيل_إلى_قاموس` | `weave.core.schema.Skill.to_dict` | دالة |
| `ويف_كور_ستشيما_سكيل_فاليدات` | `weave.core.schema.Skill.validate` | دالة |
| `ويف_كور_سيليكتور_ويف_سيليكتور` | `weave.core.selector.WeaveSelector` | دالة |
| `ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت` | `weave.core.selector.WeaveSelector.select` | دالة |
| `ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت_كل` | `weave.core.selector.WeaveSelector.select_all` | دالة |
| `ويف_كور_سيليكتور_ويف_سيليكتور_سيليكت_مانوال` | `weave.core.selector.WeaveSelector.select_manual` | دالة |
| `ويف_كور_كومبوسير_ويف_كومبوسير` | `weave.core.composer.WeaveComposer` | دالة |
| `ويف_كور_كومبوسير_ويف_كومبوسير_ديتيكت_كونفليكتس` | `weave.core.composer.WeaveComposer.detect_conflicts` | دالة |
| `ويف_كور_كومبوسير_ويف_كومبوسير_كومبوس` | `weave.core.composer.WeaveComposer.compose` | دالة |
| `ويف_كور_كومبوسير_ويف_كومبوسير_كومبوس_مينيمال` | `weave.core.composer.WeaveComposer.compose_minimal` | دالة |
| `ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير` | `weave.core.embedder.SentenceTransformerEmbedder` | دالة |
| `ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير_يمبيد` | `weave.core.embedder.SentenceTransformerEmbedder.embed` | دالة |
| `ويف_كور_يمبيدير_سينتينك_ترانسفورمير_يمبيدير_يمبيد_سكيل` | `weave.core.embedder.SentenceTransformerEmbedder.embed_skill` | دالة |
| `ويف_كور_يمبيدير_كوسين_سيميلاريتي` | `weave.core.embedder.cosine_similarity` | دالة |
| `ويف_سيرفير_اب_سيسيون_FILE` | `weave.server.app.SESSION_FILE` | ثابت |
| `ويف_كلي_كويري_كوماند_سيسيون_FILE` | `weave.cli.query_command.SESSION_FILE` | ثابت |
| `ويف_كلي_مين_سيسيون_FILE` | `weave.cli.main.SESSION_FILE` | ثابت |
| `ويف_كور_ادابتيرس_مانيفيست_مانيفيست_فيلينام` | `weave.core.adapters.manifest.MANIFEST_FILENAME` | ثابت |
| `ويف_كور_كومبوسير_SKILL_سيباراتور` | `weave.core.composer.SKILL_SEPARATOR` | ثابت |
| `ويف_كور_كومبوسير_ويف_كومبوسير_كونفليكت_سيميلاريتي_ثريشولد` | `weave.core.composer.WeaveComposer.CONFLICT_SIMILARITY_THRESHOLD` | ثابت |
