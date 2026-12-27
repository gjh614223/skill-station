# English mappings for Skill Station.
# Scope: UI chrome and structured editorial fields only. Verbatim SKILL.md
# descriptions remain untouched; Chinese editorial summaries are labeled as such.

CATEGORY_EN = {
 '文案与表达':'Copy & Writing','视频与音频':'Video & Audio','PPT 与文档':'Slides & Documents',
 '网页与设计':'Web & Design','复刻与逆向':'Reverse & Remake','工程研发':'Software Engineering',
 '知识与阅读':'Knowledge & Reading','本地模型与自动化':'Local Models & Automation','游戏与 3D':'Games & 3D',
}

COMPARISON_TITLE_EN = {
 'A · AI 视频生成与模板化渲染':'A · AI Video Generation & Template Rendering',
 'B · 配音、口型与后期封装':'B · Voice, Lip-Sync & Post-Production',
 'C · 视频逆向、复刻与二创工具':'C · Video Reverse-Engineering & Remake',
 'D · 文案写作、润色与提示词优化':'D · Copywriting, Polishing & Prompt Optimization',
 'E · PPT、Word、PDF 与 OCR 转换':'E · Slides, Word, PDF & OCR Conversion',
 'F · 网页设计、动效与设计系统':'F · Web Design, Motion & Design Systems',
 'G · 工程流程与研发方法论':'G · Engineering Workflows & Methodologies',
 'H · 本地模型、积分与日常自动化':'H · Local Models, Credits & Daily Automation',
 'I · 知识库、阅读与研究':'I · Knowledge Bases, Reading & Research',
}

COL_EN = {
 '技能':'Skill','技能/家族':'Skill / Family','状态':'Status','类别':'Category',
 '定位':'Positioning','功能定位':'Functional Role','定位与输入 → 输出':'Positioning & Input → Output',
 '输入 → 输出':'Input → Output','核心方法':'Core Method','核心资产':'Core Assets',
 '边界与成本':'Limits & Cost','适用场景':'Best For','典型用法':'Typical Use',
 '复刻粒度':'Remake Granularity','主要能力':'Main Capability','技术路线':'Technical Route',
 '解决的具体问题':'Specific Problem Solved','解决的问题':'Problem Solved','用途':'Purpose',
 '执行方式':'Execution','注意事项':'Caveats','隐私/依赖特征':'Privacy / Dependencies',
 '与同类差异':'Difference from Peers','与其他体系差异':'Difference from Other Systems',
 '与其他技能关系':'Relation to Other Skills',
 '功能说明（原始描述 / 整理摘要）':'Function (Original Description / Editorial Summary)',
 '场景 / 操作':'Scenes / Action','场景':'Scenes','说明':'Notes',
 '仓库':'Repository','Star':'Stars','SKILL.md 总数 / 本页列出':'SKILL.md Total / Listed',
 '同名或同类已有':'Already Installed / Equivalent','最近推送 / 简介':'Last Push / Description',
 '步骤':'Step','调用技能':'Skill Invoked','动作':'Action','示例提问 / 指令':'Example Prompt',
 '已安装':'Installed','内置/插件':'Built-in / Plugin','GitHub 未安装':'GitHub · Not Installed',
}

RECIPE_TITLE_EN = {
 '文案创作与去 AI 味':'Copywriting & De-AI Polishing',
 '短视频 / 讲解片生产':'Short Video / Explainer Production',
 'PPT 与文档交付':'Slides & Document Delivery',
 '网页、看板与在线发布':'Websites, Dashboards & Publishing',
 '复刻 / 复刻工具':'Remaking & Replication Tools',
}

BUNDLES_EN = {
 'remake':{'tag':'SYNERGY CHAIN 01','title':'Video Reverse → Remake → Audio-Video Assembly',
  'synergy':'Use rea-video to classify each shot and post-production layer first, then route to the matching remake pipeline, and finish with lip-sync and voice — avoiding blind generation.'},
 'web':{'tag':'SYNERGY CHAIN 02','title':'Visual Spec → Interactive Build → Publish',
  'synergy':'Design skills define tokens and motion language; workbuddy-html builds the interactive page; cloud-service and publishing skills handle persistence and sharing without duplicating work.'},
 'copy_video':{'tag':'SYNERGY CHAIN 03','title':'Prompt → Humanized Copy → Explainer Video',
  'synergy':'prompt-optimizer pins the brief, humanizer-pro-zh removes mechanical phrasing, and html-explainer renders deterministic frames with synced subtitles and voice.'},
 'ppt':{'tag':'SYNERGY CHAIN 04','title':'Scans / Images → Editable Documents',
  'synergy':'Sensitive scans stay offline with local OCR; slide images use object-level restoration; new decks start directly from the built-in PPT skill.'},
 'eng':{'tag':'SYNERGY CHAIN 05','title':'Align → Spec → Tickets → Tested Delivery',
  'synergy':'setup-matt-pocock-skills binds the repo, ask-matt routes, grilling pins intent, to-spec / to-tickets codify it, and implement drives tdd and code-review internally.'},
 'github_pack':{'tag':'GITHUB ONE-CLICK PACK','title':'Visual & Camera Boost Pack (4 not installed)',
  'synergy':'Adds official frontend design, canvas visuals and two code-driven video skills not yet installed locally, complementing fashion-web-design and html-explainer.'},
}

CAT_NOTES_EN = {
 '文案与表达':'Prompt optimization, de-AI polishing, multilingual editing and agent-facing writing rules',
 '视频与音频':'Model generation, deterministic rendering, dubbing, lip-sync, editing and packaging',
 'PPT 与文档':'PPT/Word/PDF creation and parsing, image-to-editable slides, local and cloud OCR',
 '网页与设计':'Brand DESIGN.md, motion prompts, design systems, dashboards and publishing',
 '复刻与逆向':'Reference video breakdown, same-style remaking, social repurposing and software reverse-engineering',
 '工程研发':'Requirement alignment, specs and tickets, TDD, diagnosis, architecture, review and guardrails',
 '知识与阅读':'WeRead, IMA, knowledge taxonomy, vocabulary maintenance and real-time retrieval',
 '本地模型与自动化':'Local model deployment, zero-credit image generation, daily rewards and usage analysis',
 '游戏与 3D':'Browser games, 3D miniature scenes and stereoscopic picture books',
}

GROUPS_EN = {
 'video_gen':'A · AI Video Generation & Template Rendering',
 'video_post':'B · Voice, Lip-Sync & Post-Production',
 'video_remake':'C · Video Reverse-Engineering & Remake',
 'copy':'D · Copywriting & De-AI Polishing',
 'ppt_doc':'E · Slides, Documents & OCR Conversion',
 'web_design':'F · Web Design & Visual Systems',
 'engineering':'G · Engineering Workflows & Methodologies',
 'automation':'H · Credits, Local Models & Daily Automation',
 'knowledge':'I · Knowledge Bases, Reading & Research',
}

SCENES_EN = {'文案':'Copy','视频':'Video','PPT':'Slides','网页':'Web','复刻工具':'Remake Tools'}

PHRASES_EN = {
 '已安装':'Installed','内置/插件':'Built-in / Plugin','GitHub 未安装':'GitHub · Not Installed',
 '已安装同名技能':'Same-name skill installed locally',
 '已安装同名技能（本页已加载）':'Same-name skill installed locally (loaded on this page)',
 '已有内置同名入口':'Built-in entry with the same name',
 '已有内置同类（workbuddy-docx）':'Built-in equivalent (workbuddy-docx)',
 '已有内置同类（workbuddy-pptx）':'Built-in equivalent (workbuddy-pptx)',
 '已有内置同类（workbuddy-pdf）':'Built-in equivalent (workbuddy-pdf)',
 '已有内置同类（workbuddy-sheetagent）':'Built-in equivalent (workbuddy-sheetagent)',
 '由当前会话技能目录提供，非本地 ~/.workbuddy/skills 文件':
   'Provided by the current session skill directory, not a local ~/.workbuddy/skills file',
}

COMPARISON_TEXT_EN = {
 'video_gen':{
  'lead':'This group solves "text/image to finished video" generation. Differences lie in output controllability, dependence on external model APIs, and whether deterministic frame-by-frame rendering is required.',
  'takeaway':'Selection judgment (editorial): for realistic model-generated motion choose seedance-2-0 / agnes-video-flash / infimind; for precise text/data sync and repeatable edits choose html-explainer / cinetic / daily-news-flash-video; for serialized commerce drama use ai-video-drama-workbench.'},
 'video_post':{
  'lead':'This group does not generate visuals; it completes audio, lip-sync, subtitles and packaging, and is typically chained after Group A or Group C.',
  'takeaway':'Selection judgment (editorial): use rhubarb-lip-sync for 2D animation lip-sync and wav2lip for real-person footage; when zero credits are required and host footage already exists, realperson-anim-video is the shorter path.'},
 'video_remake':{
  'lead':'For "here is a reference video — how was it made and how do I remake it?" These tools act both as analyzers and as generators that codify a reference recipe into a reusable workflow.',
  'takeaway':'Selection judgment (editorial): start with rea-video for shot-by-shot breakdown, then route by type — mower-ear / short-video-dialogue for English teaching, pixar-kids-english-anime for 3D animation, popost for social formats; use craft-anything to reverse-engineer software.'},
 'copy':{
  'lead':'This group handles text itself: turning vague briefs into precise prompts, removing AI-sounding phrasing, and applying brand voice and internal communication standards.',
  'takeaway':'Selection judgment (editorial): use humanizer-pro-zh to remove mechanical phrasing from Chinese drafts, or humanizer-studio for multilingual text and AI-tone diagnosis; when output quality is poor, run prompt-optimizer first rather than rewriting afterward.'},
 'ppt_doc':{
  'lead':'Covers both ends of the document pipeline: creating new decks/Word files, restoring images or scans into editable objects, and fully local OCR.',
  'takeaway':'Selection judgment (editorial): start new decks with the built-in workbuddy-pptx; convert existing slides or PDFs into editable PPT with image-to-editable-ppt; for confidential scans prefer local-ocr / pdf-local-ocr to avoid cloud uploads.'},
 'web_design':{
  'lead':'Supplies the rules and assets for "how it should look": brand DESIGN.md, motion prompts, style templates, plus built-in construction for dashboards and workbenches.',
  'takeaway':'Selection judgment (editorial): the three installed design skills (fashion-web-design / web-design-system / awesome-design-md) overlap heavily; lead with fashion-web-design + awesome-design-md and skip similar GitHub prompt packs; add workbuddy-html + cloud-service + "Publish as App" for data interaction and deployment.'},
 'engineering':{
  'lead':'The stable set of Matt Pocock engineering skills (30) and the ponytail family (6) are fully installed locally, along with the superpowers entry point. The table contrasts the core chain with major alternatives.',
  'takeaway':'Selection judgment (editorial): for medium-to-large work use ask-matt → grilling → to-spec → to-tickets → implement; for small daily changes ponytail + tdd + code-review suffice; choose Matt Pocock when you want tighter control, or superpowers when you prefer an enforced pipeline.'},
 'automation':{
  'lead':'Closely tied to the local machine and WorkBuddy account system, covering offline inference, zero-credit image generation and daily credit collection.',
  'takeaway':'Selection judgment (editorial): several credit-automation skills overlap (workbuddy-daily-rewards-auto / buddy-daily-routine / buddy-gas-station-checkin / kouzi-buddy-points); standardize on one entry point to avoid duplicate triggers on the same day; prefer zimage-local-gen for offline image generation.'},
}

RECIPE_TEXT_EN = {
 'copy':{
  'goal':'From a vague topic to publish-ready, natural Chinese copy',
  'steps':[
   ['Rewrite a vague writing brief (audience, tone, length, evidence requirements) into an executable prompt'],
   ['Diagnose AI-sounding phrasing in the draft and rewrite it, removing hollow antithesis and template parallelism'],
   ['If the output is a spec or skill document for agents, recalibrate it against agent-facing writing rules'],
  ],
  'github':'Optional additions from anthropics/skills: brand-guidelines (brand voice), internal-comms (internal communication), doc-coauthoring (long-document co-authoring).',
  'note':'This combination is a usage recommendation derived from official skill descriptions, not an official mandated workflow.'},
 'video':{
  'goal':'Pick generation, template rendering or presenter animation by content type, then complete dubbing and subtitles',
  'steps':[
   ['Route by content: model generation for realistic motion; deterministic rendering for data/explainer content; procedural presenter animation when host footage exists'],
   ['Model-generation route: text-to-video, image-to-video, first/last frame or reference video per API capability; infimind adds a separate paid-authorization gate'],
   ['Deterministic route: HTML/CSS/GSAP or Remotion frame-by-frame output with synced voice and word-level hard subtitles'],
   ['Dubbing and lip-sync: rhubarb-lip-sync for 2D viseme timelines; wav2lip for real-person footage'],
  ],
  'github':'Optional additions: Vincentwei1021/video-shotcraft (product promo shot recipes), 0xS4N4TG/papercut-explainer (vertical papercut explainers), heygen-com/hyperframes (code-driven editing).',
  'note':'Model-generation skills typically require API quota or separate paid authorization; local rendering skills depend on ffmpeg / Remotion / Python.'},
 'ppt':{
  'goal':'Create a deck from scratch or restore existing images/scans into editable files',
  'steps':[
   ['Create a new .pptx from a topic, outline or source material; or read and edit an existing deck'],
   ['Convert slide screenshots or PDF pages into native, editable PPT with separate objects'],
   ['Choose by privacy need: local OCR to a searchable two-layer PDF, or restore to official-document Word layout'],
  ],
  'github':'Optional additions from anthropics/skills: pptx / docx / xlsx / pdf; WorkBuddy already ships built-in equivalents, so reinstallation is usually unnecessary.',
  'note':'For confidential or sensitive documents, prefer the offline local OCR route.'},
 'web':{
  'goal':'Balance visual standards, data interaction and deployment',
  'steps':[
   ['Define visual standards first: pick a style from 54 brand DESIGN.md files and apply 16 motion prompts'],
   ['For dashboards, collection forms or workbenches, use the built-in skill to build an interactive page'],
   ['Add managed cloud service when backend/storage/login is needed, then publish an online link'],
  ],
  'github':'Optional additions: frontend-design, theme-factory, web-artifacts-builder, webapp-testing, logo-design-skill; installed local design skills already cover most needs.',
  'note':'Visual-spec and implementation skills are complementary: specify first, build second, publish last.'},
 'remake':{
  'goal':'Break a reference video or shipped software down into an actionable remake plan',
  'steps':[
   ['Classify each shot as live-action / AI / 3D / 2D / code-rendered, plus post-production layers and audio rhythm, then output a remake plan'],
   ['Dispatch by type: mower-ear-bilingual-video for bilingual English animation; pixar-kids-english-anime for 3D kids English; short-video-dialogue for live-action dialogue; popost for social formats'],
   ['If the target is software, a tool or a web page, use evidence-driven feature reverse-engineering'],
   ['Turn the plan into a minimal viable page or tool implementation'],
  ],
  'github':'Beyond popost inspiration search, hyperframes (remake), video-shotcraft (shot recipes) and claude-code-best-practice can serve as references.',
  'note':'Limit remaking to owned, licensed, or study/research material; do not directly copy others\' copyrighted content.'},
}

# Fixed UI chrome strings keyed by data-i18n / data-i18n-html / data-i18n-ph.
UI_EN = {
 'brand':'SKILL STATION / SKILLS & SYNERGY BOARD',
 'updateBtn':'Refresh Content',
 'heroTitle':'Turn Skills<br>Into <em>Capability</em>',
 'heroLead':'A complete inventory of locally installed skills, WorkBuddy built-in capabilities and public GitHub skills. Explore synergy chains by scenario, compare peers side by side, and install missing skills in one click.',
 'gotoBundles':'Explore Synergy Chains ↓',
 'hInstalled':'Installed locally',
 'hMissing':'Not installed (GitHub)',
 'hBundles':'Synergy chains',
 'navOverview':'Overview','navBundles':'Synergy','navCatalog':'Catalog',
 'navCompare':'Compare','navRecipes':'Recipes','navSources':'Sources',
 'ovTitle':'Inventory & Distribution',
 'ovLead':'The counts below are verifiable facts; collection details appear in "Sources & Method" at the end. Visual design, categories and comparisons are editorial work by this board.',
 'calloutK':'LOADED · @skill:setup-matt-pocock-skills',
 'calloutP':'This skill is the repository bootstrap entry for the <span class="mono">mattpocock/skills</span> engineering family: it binds the issue tracker, triage label vocabulary and <span class="mono">GLOSSARY.md</span> / ADR layout, providing prerequisite configuration for <span class="mono">to-spec</span>, <span class="mono">to-tickets</span> and <span class="mono">triage</span>. This page only includes and explains the skill; the current workspace has no git repository or <span class="mono">CLAUDE.md / AGENTS.md</span>, so no setup writes were executed against any code repository.',
 'catDist':'Distribution by Category',
 'thCategory':'Category','thInstalled':'Installed','thBuiltin':'Built-in / Plugin',
 'thGithub':'Not Installed (GitHub)','thNotes':'Notes',
 'ghRepos':'GitHub Skill Repositories',
 'ghLead':'"Listed here" counts only entries with a verified official description; large collections show a curated subset. Stars and last-push dates come from the GitHub API (2026-12-27).',
 'thRepo':'Repository','thStars':'Stars','thTotal':'SKILL.md Total / Listed',
 'thEquiv':'Already Installed / Equivalent','thPush':'Last Push / Description',
 'boundaryNote':'<strong>Fact vs. editorial boundary:</strong> skill names, original descriptions, repository stars and file paths are verifiable facts; Chinese categories, comparison conclusions and scenario combinations are editorial recommendations. "Not installed (GitHub)" only means no same-name skill exists in the local directory; runtime behavior on this machine has not been tested.',
 'bundlesTitle':'Synergy Chains · One-Click Assembly',
 'bundlesLead':'Single skills solve isolated points; chains form pipelines. Each chain is ordered so one step\'s output feeds the next. Click any node for details, or "Install Missing" to write files into your local skills directory.',
 'installNote':'<strong>Installation mechanism (fact):</strong> "One-click install" uses the local service to extract files from the <code>SKILL.md</code> directory of the matching GitHub repository and write them to <code>C:\\Users\\cingo\\.workbuddy\\skills\\&lt;name&gt;\\</code>. Only whitelisted, verified catalog entries are permitted, and the page refreshes automatically afterward. In a static preview there is no write access; the equivalent command is shown for copying instead.',
 'catalogTitle':'Skill Catalog',
 'catalogLead':'Click a row for details; use "Install" on not-installed GitHub entries to install in one click.',
 'qPh':'Search name, description, scenario…',
 'fStatusAll':'All statuses','fCatAll':'All categories','fSceneAll':'All scenarios',
 'thSkill':'Skill','thStatus':'Status','thFunction':'Function (Original Description / Editorial Summary)','thScenes':'Scenes / Action',
 'compareTitle':'Category Comparison',
 'compareLead':'Side-by-side comparison of peer skills; the "Selection Judgment" below each table is an editorial and speculative recommendation.',
 'recipesTitle':'Scenario Recipes',
 'recipesLead':'Skill combinations for copywriting, video, slides, web and remake tools; the combinations themselves are usage recommendations.',
 'sourcesTitle':'Sources, Collection Method & Citations',
 'methodTitle':'Collection Method (Facts)',
 'methodLead':'Local data was parsed on 2026-12-27 from YAML frontmatter in <span class="mono">C:\\Users\\cingo\\.workbuddy\\skills\\*\\SKILL.md</span>; built-in/plugin skills come from the current WorkBuddy session\'s public skill directory; GitHub data was obtained via the GitHub REST API and codeload archives by parsing <code>SKILL.md</code> frontmatter. Only entries with a verified official description are included; uninstalled skills have not been run locally.',
 'citesTitle':'Citations (MLA)',
 'safetyNote':'<strong>Security note (editorial):</strong> community skills may contain prompt injection or bundled scripts. One-click install extracts files only from the corresponding skill directory of whitelisted repositories; always read a third-party <code>SKILL.md</code> and its scripts before installing.',
 'dockLabel':'Quick Action Dock',
 'dockOverview':'Overview','dockBundles':'Chains','dockCatalog':'Catalog',
 'dockCompare':'Compare','dockRecipes':'Recipes','dockSources':'Sources',
 'dockUpdate':'Refresh',
 'closeDrawer':'Close',
 'statusInstalled':'Installed','statusBuiltin':'Built-in / Plugin','statusGithub':'GitHub · Not Installed',
 'installedBadge':'Installed','builtinBadge':'Built-in / Plugin','githubBadge':'GitHub · Not Installed',
 'sameCategory':'Same-class available','allReady':'All present',
 'installMissing':'Install Missing ({n})','installing':'Installing…','install':'Install',
 'nodeTitle':'Click to view skill details','nodeMissing':'This node is not listed in the current catalog',
 'summaryLine':'Editorial summary (zh) · original description in details',
 'resultCount':'{a} entries total; showing {b}.','loadMore':'Show more',
 'drawerClose':'Close','drawerGhFile':'GitHub file:','drawerCat':'Category:','drawerGroup':'Comparison group:',
 'drawerScenes':'Scene tags:','drawerSource':'Source:','drawerSummary':'Functional Summary (zh, Based on Original Description)',
 'drawerInstall':'One-click install to local skills directory','drawerCmd':'Equivalent Command (skills CLI)',
 'copy':'Copy','copied':'Copied','drawerRaw':'Original Description (verbatim)',
 'drawerBoundary':'<strong>Fact boundary:</strong> the original description is taken verbatim from the corresponding <code>SKILL.md</code> frontmatter; the functional summary and categorization are editorial summaries by this board.',
 'cmpNoteLabel':'Selection Judgment (Editorial / Speculative):','cmpPrefixZh':'选型判断（整理）：',
 'recipeGoal':'Goal:','recipeStep':'Step','recipeSkill':'Skill Invoked','recipeAction':'Action','recipePrompt':'Example Prompt',
 'recipeGithub':'Optional GitHub skills:','recipeNote':'Boundary & Notes:',
 'lastUpdate':'Last update:','modeQuick':'local only','modeFull':'full',
 'updating':'Refreshing local skills and GitHub catalog…','updateFailed':'Update failed:',
 'updateDone':'Content updated, reloading…','updatePending':'Update still running; refresh the page shortly',
 'staticPreview':'Static preview cannot trigger updates',
 'staticHint':'Static preview cannot write files. Double-click <code>update_board.bat</code>, or run <code>python server.py</code> and open <code>http://127.0.0.1:8765/</code>.',
 'installToast':'Installed {n} skill(s), reloading…',
 'installPartial':'Install result: {a}/{b} succeeded; {err}',
 'installStatic':'Static preview cannot write locally. Run <code>python server.py</code> and open http://127.0.0.1:8765/ to install, or copy the command: {cmd}',
 'navNote':'TOTAL {n} ENTRIES',
}
