# -*- coding: utf-8 -*-
"""Build the Skill Station demonstration board from verified local + GitHub skill inventories."""
import json, os, re, html

BASE = r'C:/Users/cingo/WorkBuddy/spaces/2026_12_27_10-02-56'
LOCAL = os.path.join(BASE, 'data', 'local_skills.json')
GITHUB = os.path.join(BASE, 'data', 'github_skills.json')
TEMPLATE = os.path.join(BASE, 'template.html')
OUTPUT = os.path.join(BASE, 'skill-station.html')

local = json.load(open(LOCAL, encoding='utf-8'))
gh = json.load(open(GITHUB, encoding='utf-8'))

# Built-in / plugin skills visible in the WorkBuddy skill catalog (not stored in ~/.workbuddy/skills).
# Entries: (name, Chinese functional summary, category, scenes)
BUILTIN = [
 ('buddy-image-processing','对已有图片做文字/水印去除、通用增强、人像美化、修复与抠图','design','网页与设计'),
 ('buddy-multimodal-generation','多模态内容生成入口（图像、视频、3D 的通用生成路由）','video','视频与音频'),
 ('cloud-service','网站或小程序需要后端、数据库、用户认证、文件存储与免密钥大模型调用时的托管方案','web','网页与设计'),
 ('expert-manager','创建、编辑或审查 WorkBuddy 专家与专家包','engineering','工程研发'),
 ('find-skills','发现并安装尚未安装的技能','engineering','工程研发'),
 ('geo-map-compliance-guard','地图类内容的合规检查','web','网页与设计'),
 ('library','资料库/知识库/网盘/空间中的文档、表格、HTML、链接等资产的管理入口','knowledge','知识与阅读'),
 ('marketplace-skill-installer','从市场安装技能包','engineering','工程研发'),
 ('mini-program-development','微信小程序开发、预览、校验与托管发布','web','网页与设计'),
 ('plugin-creator','创建 WorkBuddy 插件','engineering','工程研发'),
 ('recommend-experts','按任务领域推荐合适的专家','engineering','工程研发'),
 ('recommend-plugins','按任务需要推荐外部连接器或专家','engineering','工程研发'),
 ('skill-creator','指导创建有效的新技能或更新现有技能','engineering','工程研发'),
 ('tdoc-orchestrator','腾讯文档相关任务的编排入口','docs','PPT 与文档'),
 ('tencent-docs','腾讯文档个人版在线文档的创建、读取与编辑','docs','PPT 与文档'),
 ('tencent-saas-docs','腾讯文档企业版（saas.docs.qq.com）在线文档与知识库空间管理','docs','PPT 与文档'),
 ('weixinpay-feedback','微信支付问题反馈','automation','本地模型与自动化'),
 ('weixinpay-pay','微信支付 AI 专属卡支付与重试确认','automation','本地模型与自动化'),
 ('weixinpay-register','微信支付商户/账户注册引导','automation','本地模型与自动化'),
 ('workbuddy-docx','本地 Word 文档创作、读取、编辑、排版美化与套版','docs','PPT 与文档'),
 ('workbuddy-html','数据驱动的工作台、实时看板、数据页、收集表与追踪器构建及同款复刻','web','网页与设计'),
 ('workbuddy-local-office-edit','通过 editor_sdk 实时读写本机 Office/WPS 文件','docs','PPT 与文档'),
 ('workbuddy-office-routing','本地 PDF/Word/PPT/XMind 任务的路由入口','docs','PPT 与文档'),
 ('workbuddy-pdf','本地 PDF 读取、摘要、检索、文字与表格提取及版面核验','docs','PPT 与文档'),
 ('workbuddy-pptx','PowerPoint 演示文稿创建、理解与编辑','docs','PPT 与文档'),
 ('workbuddy-sheetagent','本地电子表格读取、查询、编辑、分析、公式与图表','docs','PPT 与文档'),
 ('workbuddy-xmind','XMind 脑图编辑与生成','docs','PPT 与文档'),
 ('发布为应用','将本地项目发布为在线链接，或取消发布','web','网页与设计'),
 ('github','GitHub 连接器：仓库、Issue、PR、代码搜索与文件操作','engineering','工程研发'),
 ('tmeet-skill','腾讯会议日程、录制、纪要、逐字稿与会中控制','automation','本地模型与自动化'),
 ('lexiang-knowledge-base','乐享知识库搜索、写入、编辑与文件管理','knowledge','知识与阅读'),
 ('remotion-docs-skill','检索 Remotion 官方文档与代码示例','video','视频与音频'),
 ('jicheng-remotion-docs','Remotion 文档检索（连接器版）','video','视频与音频'),
]

CATEGORY_ORDER = [
 '文案与表达','视频与音频','PPT 与文档','网页与设计','复刻与逆向',
 '工程研发','知识与阅读','本地模型与自动化','游戏与 3D'
]

# Keyword-based classification for skills without a curated assignment.
CAT_RULES = [
 ('文案与表达', r'humanizer|prompt-optimizer|h3-prompt|writing-for-agents|copy|internal-comms|brand-guidelines|doc-coauthoring|academy-guide|caveman|writing-'),
 ('视频与音频', r'video|cinetic|seedance|agnes|voicestudio|wav2lip|rhubarb|sound|music|audio|gif-creator|hyperframes|shotcraft|papercut|remotion|tts|dubbing'),
 ('PPT 与文档', r'ppt|docx|pdf|xlsx|ocr|sheet|doc-|slides|presentation|office|excel|word'),
 ('网页与设计', r'web|design|frontend|canvas|theme|style|ui-|ux|taste|unslop|logo|art|figma|tailwind|css|html|component'),
 ('复刻与逆向', r'rea-video|popost|reproduce|remake|clone|craft-anything|reverse|inspirations'),
 ('游戏与 3D', r'game|3d|craft-anything|algorithmic-art|miniature|blender'),
 ('知识与阅读', r'weread|knowledge|ima-|taxonomy|library|research|reading|notes|search|glossary|weread'),
 ('本地模型与自动化', r'credit|points|reward|checkin|daily|model-manager|workmummy|local-model|zimage|usage-analysis|crawl|schedule|mcp-builder|deploy'),
 ('工程研发', r'.*'),
]

SCENE_RULES = {
 '文案': r'humanizer|prompt-optimizer|h3-prompt|writing|copy|comms|brand|coauthor|doc-|caveman|blog|content|marketing|resume',
 '视频': r'video|cinetic|seedance|agnes|voice|wav2lip|rhubarb|gif|hyperframes|shotcraft|papercut|remotion|audio|music|dubbing|tts',
 'PPT': r'ppt|slide|presentation|deck|docx|doc|pdf|office|excel|xlsx|sheet|ocr',
 '网页': r'web|design|frontend|canvas|theme|ui-|ux|css|html|tailwind|component|taste|unslop|logo|app|site|vercel',
 '复刻工具': r'rea-video|popost|reproduce|remake|clone|craft-anything|reverse|inspirations|shotcraft|hyperframes|papercut|bilingual|pixar|short-video-dialogue',
}

# Comparison group key -> (group title, group id)
GROUPS = {
 'video_gen': 'A · AI 视频生成与模板化渲染',
 'video_post': 'B · 配音、口型与后期封装',
 'video_remake': 'C · 视频逆向、复刻与二创',
 'copy': 'D · 文案写作与去 AI 味',
 'ppt_doc': 'E · PPT、文档与 OCR 转化',
 'web_design': 'F · 网页设计与视觉系统',
 'engineering': 'G · 工程流程与研发方法论',
 'automation': 'H · 积分、本地模型与日常自动化',
 'knowledge': 'I · 知识库、阅读与研究',
}

GROUP_RULES = [
 ('video_remake', r'rea-video|popost|mower-ear|pixar-kids|short-video-dialogue|video-shotcraft|papercut-explainer|hyperframes|craft-anything'),
 ('video_post', r'rhubarb|wav2lip|voicestudio|video|cinetic'),
 ('video_gen', r'video|cinetic|seedance|agnes|html-explainer|openmotion|infimind|jisu'),
 ('copy', r'humanizer|prompt-optimizer|h3-prompt|writing-for-agents|internal-comms|brand-guidelines|doc-coauthoring|academy-guide|caveman'),
 ('ppt_doc', r'ppt|docx|pdf|xlsx|ocr|sheet|office|doc-coauthoring'),
 ('web_design', r'web|design|frontend|canvas|theme|taste|unslop|logo|algorithmic-art|ui-ux'),
 ('engineering', r'ask-matt|code-review|codebase-design|diagnos|domain-modeling|grill|implement|improve-codebase|pr$|prototype|research|setup-matt|tdd|teach|to-|triage|wayfinder|wizard|wait-what|retro|handoff|superpowers|ponytail|git-guardrails|migrate-to-shoehorn|scaffold-exercises|writing-for-agents|gstack|codegraph|mcp-builder|claude-api|security|review|plan|debug|brainstorm|worktree|verification|dispatching|executing|finishing|test-driven|systematic'),
 ('automation', r'credit|points|reward|checkin|daily|model-manager|workmummy|local-model|zimage|usage-analysis|buddy-'),
 ('knowledge', r'weread|knowledge|ima-|taxonomy|library|math-trick|wordking|anysearch'),
]

# Curated Chinese functional summaries (editorial distillation of each skill's own description).
SUMMARY = {
 'setup-matt-pocock-skills': 'Matt Pocock 工程技能库的仓库初始化入口：配置 issue tracker、triage 标签词表与领域文档布局（GLOSSARY / ADR），是 to-spec、to-tickets、triage 的前置步骤。',
 'ask-matt': '技能路由器。带着未分类的处境提问，它按当前仓库与问题类型推荐应使用的技能顺序。',
 'grilling': '持续追问的「拷问引擎」，一次一个问题、先给推荐答案，用于压力测试计划、决策或想法。',
 'grill-me': 'grilling 的手动入口，只做追问对齐，不产出文档。',
 'grill-with-docs': '在追问对齐的同时把决策写入 GLOSSARY.md 与 ADR，适合需要留痕的反复讨论。',
 'to-spec': '把已经讨论过的内容综合成规格说明并发布到 issue tracker，不做二次访谈。',
 'to-tickets': '把计划或 spec 拆成带阻塞关系的 tracer-bullet 工单，每张工单自包含、可逐张实施。',
 'implement': '按一份 spec 或一组工单实施单张工单，内部驱动 tdd，完成后调用 code-review。',
 'implement-spec': '把整份 spec 与工单当作任务图，并行派发给子 Agent 在独立 worktree 实施，再合并与评审。',
 'tdd': '红-绿-重构的测试驱动开发流程，并规定好测试的判定标准、放置位置与反模式。',
 'diagnosing-bugs': '难 bug 与性能回归的诊断循环：先建立稳定复现的「红色反馈环」，再假设、插桩、修复并补回归测试。',
 'code-review': '从固定基点起沿「规范符合度」与「需求符合度」双轴并行审查变更。',
 'codebase-design': '深模块设计词汇表（接口、接缝、深度、可测试性），为 tdd 与架构改进提供共同语言。',
 'domain-modeling': '整治项目领域语言，维护 GLOSSARY.md 并记录难以回退的 ADR。',
 'improve-codebase-architecture': '扫描代码库的可加深模块机会，输出可视化 HTML 报告，再逐项追问确认。',
 'pr': '组织 PR 正文：最小可视化证据、改动前后有效性证据与单向门/双向门判断。',
 'triage': '对外部进入的 issue / PR 走分诊状态机：分类、验证、必要时追问，输出智能体可直接执行的简述。',
 'wayfinder': '面对一次会话装不下且路线不清的大型工作，在 tracker 上建立决策地图并逐条消解，最终交接给 to-spec。',
 'handoff': '把当前对话压缩成可移植的交接文档，供另一 Agent 或新会话接手。',
 'retro': '对一次编码会话做复盘，提炼可防止同类问题的机制。',
 'prototype': '构建一次性可抛原型，用来回答「必须跑起来才知道」的设计问题。',
 'research': '针对高可信一手来源调研问题，并把结论写成仓库内的 Markdown 文件。',
 'teach': '在当前工作区中讲解一个概念或技能并产出学习记录。',
 'to-questionnaire': '把自己无法回答的决策转化为供他人填写的问卷。',
 'wait-what': '要求把上一段没说明白的内容重新表达。',
 'wizard': '生成交互式 bash 向导，引导人类完成只有本人能做的凭据或后台配置步骤。',
 'writing-for-agents': '面向 Agent 的文档写作规范，用于创建/编辑技能与 AGENTS.md、CLAUDE.md。',
 'ponytail': '以必要性阶梯交付最小完整改动，抑制过度抽象与过度设计。',
 'ponytail-audit': '审计改动中的不必要复杂度与过度设计。',
 'ponytail-debt': '盘点因过度设计累积的技术债务。',
 'ponytail-gain': '评估精简改动带来的收益。',
 'ponytail-help': 'ponytail 家族的使用说明与入口。',
 'ponytail-review': '从「少写代码」视角审查方案与 diff。',
 'superpowers': 'Agent 软件工程方法论总入口：先头脑风暴与规格、再实施计划、强制 TDD、子代理开发与 systematic debugging。',
 'setup-matt-pocock-skills ': '',
 'agnes-video-flash': '通过 Agnes AI API 调用 Agnes Video 2.5 Flash，支持文生视频、首尾帧关键帧、图片/音频参考视频。',
 'ai-video-drama-workbench': '中文 AI 短剧带货工作台：从剧情类型、剧本、角色资产库、分镜、Seedance 提示词到音画合成双版本成片的端到端流水线。',
 'cinetic': '面向 Cinetic Remotion kit 的导演、动画、配乐与审片技能，适用于既有 Cinetic 项目与 React/Remotion 视频请求。',
 'cinetic-studio': '从简短 brief 或参考片出发，制作发布广告、产品更新、动效图形、动态排版与 VFX，并负责节奏与母版校验。',
 'daily-global-roast-video': '每日抓取东西方热点，生成中英双语、BREAKING 新闻包装的善意戏谑竖屏短视频，并分发 X、抖音、头条。',
 'daily-news-flash-video': '新闻/财经速递短视频流水线：WebSearch 抓要点 → Remotion 渲染 → 神经网络中文配音 → 合成 BGM → 按配音实测时长用 ffmpeg 出片。',
 'html-explainer': '把任意主题做成 HTML/CSS/GSAP 讲解视频并逐帧渲染成 MP4，内置 23 种模板风格、配音与词级硬字幕，强调确定性音画同步。',
 'infimind-video-generation': '基于文本/图片/视频/音频素材完成视频生成预检、单独费用授权、任务创建与状态跟踪，支持文生、图生、首尾帧、多模态参考与视频编辑。',
 'jisu-image-video-skill': '极速 AI 生图/改图/生视频通道：图片 Auto 路由，视频先查实时模型能力与价格再确认生成与下载。',
 'live-dialogue-video': '制作两位真人角色在同一场景英文对谈讲解热点的 1080×1920 竖屏短视频，并可一键发布 X 与抖音。',
 'mower-ear-bilingual-video': '复刻「磨耳英语」式双语字幕动画学习视频：底部逐句双语字幕、CEFR 角标、画中画贴纸与垫底音乐，含现成素材二创与 AI 从零生成两条路线。',
 'pixar-kids-english-anime': '复刻皮克斯风 3D 儿童英语动画短视频：逆向拆解参考片后走角色设定、逐镜生成、童声配音、双语字幕与合成流程。',
 'realperson-anim-video': '用已有真人肖像与场景图程序化生成会说话的真人动画（唇形、表情、呼吸、运镜、双语字幕），Edge TTS 配音、全程本地渲染、零积分。',
 'rhubarb-lip-sync': '用本地 Rhubarb Lip Sync CLI 从语音提取 viseme 口型时间轴，导出 TSV/XML/JSON/dat；面向 2D 动画，不是真人视频逐像素对口型。',
 'seedance-2-0': '面向 Seedance 2.0 的 AI 视频生成技能，覆盖裸接口与全部公开模式，用于广告、TVC、带货、短剧、漫剧等。',
 'short-video-dialogue': '从参考短视频抽取「双语情景英语教学」配方，复刻为真人出镜、动作表情到位、声画字幕同步的原创情景短剧。',
 'voicestudio': '通过 VoiceStudio REST API 或 MCP 生成语音、转写音频，并自动化配音与旁白工作流。',
 'wav2lip': '在本机 PyTorch CPU 环境运行 Wav2Lip，让照片或视频按配音同步口型，支持环境修复与参数调优。',
 'h3-prompt-writing': '编写 MiniMax H3 视频生成提示词：T2VA/I2VA/FL2VA/L2VA/Ref2VA 结构、音景与非叙事配乐、关键帧对齐与参考标签定义。',
 'openmotion': '连接 OpenMotion/OpenGame 云端 MCP，创建与编辑动效视频或浏览器游戏，处理首次接入 OAuth/PAT 与专家路由。',
 'openmotion-workbuddy': 'WorkBuddy 版 OpenMotion 入口，覆盖首次引导以及 recreate、template、director、production、media、design、game 工作流。',
 'videodownload': '下载视频素材的辅助技能。',
 'humanizer-pro-zh': '深度去除大模型文本的机械感与模板化：消除虚空打靶、过度对仗、生硬排比与虚假数据，重塑自然叙述节奏。',
 'humanizer-studio': '去 AI 味文本人化工作室：检测套路词与机械排比并改写为自然文案，支持简中、繁中、英文、日文。',
 'prompt-optimizer': '把模糊请求改写成精确提示词，结合 3300+ 模板库与 LLM 元提示优化；仅在用户显式开启时激活。',
 'fashion-web-design': '时尚网页制作引擎：四层设计理念、16 项核心动效提示词、7 大资源站与 54 套品牌级 DESIGN.md 模板。',
 'web-design-system': '网页设计与动效系统提示词引擎：16 项核心动效提示词、设计理念分层与资源站调阅入口。',
 'web-design-motion-system': '网页设计动效系统的专项模块（本地元数据仍为占位描述，实际能力以 SKILL.md 正文为准）。',
 'awesome-design-md': '收录 Vercel、Stripe、Linear、Notion、Figma 等 54 份真实品牌 DESIGN.md，用于按指定品牌风格生成 UI 或查阅设计令牌。',
 'image-to-editable-ppt': '把幻灯片图片或 PDF 页转为高保真、原生可编辑的 PowerPoint，独立对象、可控变换、叠加校准与结构校验。',
 'minimax-docx': '基于 MiniMax 能力的 Word 文档生成与编辑技能。',
 'scan-pdf-to-docx': '把扫描版 PDF/图片版公文识别并还原为可编辑 Word，按党政机关公文版式生成并导出预览验证。',
 'pdf-text-extractor': '批量提取文本型 PDF 的文字层并统计字数页数，输出纯文本/Markdown/JSON；扫描件会明确提示环境依赖。',
 'pdf-local-ocr': '把扫描件/图片型 PDF 批量 OCR 成可检索双层 PDF，纯本地、零 token，便于后续 AI 直接读取。',
 'local-ocr': '本地离线 RapidOCR（中英文），识别图片、扫描件、截图与批量文件夹，不联网不上传，首次需部署环境。',
 'image-ocr': '图片文字识别，默认腾讯云 OCR、支持阿里云 OCR 双后端，补充不原生支持图片识别的模型。',
 'rea-video': '逆向拆解参考视频：逐镜头判断实拍/AI/3D/2D/代码渲染、后期叠加层、音轨与剪辑节奏，并给出可执行复刻方案。',
 'popost': '按参考视频做带新内容的复刻，制作与编辑社交媒体图文帖，并保存Supported平台链接到灵感库。',
 'craft-anything': '通过 Craft Anything MCP 工具对已发布软件做证据驱动的逆向研究，在项目内持久化 brief、计划、假设、发现与交接。',
 'weread-skills': '微信读书助手：搜书、书架管理、笔记划线、书评与阅读统计。',
 'xixi-weread-skill': '把微信读书书架与划线笔记整理成本地 HTML 阅读库，支持 init 与 read <书名> 两条命令。',
 'knowledge-taxonomy-workflow': '按年级/学段、程度、难度、知识点对知识库做多层次梳理，产出可执行梳理引擎与页面。',
 'ima-skill': 'IMA 笔记与知识库一体化技能，内置笔记与知识库两个模块。',
 'wordking-library-updater': '「单词王者」词库更新流水线：选课、查重、写阶段文件、挂载批次、质量闸门、构建、覆盖发布与线上验证。',
 'math-trick-skill-builder': '为数学大招/解题模型批量生成技能卡、立体动画参数与同步例题，并写入数据层与闸门。',
 'local-model-check': '判断开源模型能否在本机运行，查询魔搭权重、探测硬件、给出结论与替代方案，用户确认后执行部署。',
 'model-manager-gui': '本地模型管理界面相关技能（本地元数据 description 为空，具体能力以 SKILL.md 正文为准）。',
 'workmummy': '把本机变成离线本地大模型服务并接入 WorkBuddy，覆盖模型下载、更新、卸载、体检配置、悬浮助手与网页管理面板。',
 'zimage-local-gen': '本机零积分 AI 生图通道（Z-Image Turbo + ComfyUI），用于配图/封面/主视觉且可商用无水印。',
 'ai-credit-daily': '管理 19 个 AI 平台每日免费额度与积分领取节奏：今日待领清单、按清零紧急度排序、打卡记录与月度报告，不索取凭据。',
 'buddy-credits': 'WorkBuddy 积分相关辅助技能（以 SKILL.md 正文为准）。',
 'buddy-daily-routine': '自包含执行 WorkBuddy 每日两项积分任务（派喵旅行 + 加油站签到），内置 WBIPC 客户端，两项独立容错。',
 'buddy-gas-station-checkin': '通过本机登录态调用官方签到接口领取 WorkBuddy 每日积分，幂等、不碰界面、无需扫码。',
 'kouzi-buddy-points': 'Buddy 加油站积分提醒与打卡追踪，含连续签到里程碑与补登保护；仅提醒追踪，不模拟点击或逆向接口。',
 'workbuddy-daily-rewards-auto': '零参数一条命令跑完 WorkBuddy 每日积分：签到、派猫旅行、成长中心任务、连签兑换与免费抽奖。',
 'workbuddy-usage-analysis': '分析 WorkBuddy 使用明细并生成含成本、趋势、异常与积分过期分析的中文报告。',
 'game-anything': '引导模式制作规则自洽的原创浏览器游戏，含检查点规划、可玩反馈复核与交付校验。',
 'handcraft-3d-studio': '通用 3D 手工微缩视觉创作工坊：一次建景、全形态复用输出交互 3D 场景、立体有声绘本、横竖屏宣传片与海报。',
 'git-guardrails-claude-code': '为 Claude Code 配置 hooks，在执行前阻断 push、reset --hard、clean 等危险 git 命令。',
 'migrate-to-shoehorn': '把测试文件中的 as 类型断言迁移到 @total-typescript/shoehorn。',
 'scaffold-exercises': '生成可通过 lint 的练习目录结构（章节、题目、解答与讲解）。',
}

# GitHub skills to include from large catalogs: curated subset with explicit reason.
GITHUB_CAPS = {
 'garrytan/gstack': 20,
 'trailofbits/skills': 18,
 'ComposioHQ/awesome-claude-skills': 20,
}

# GitHub skills that are effectively already present locally or as built-ins.
ALREADY_EQUIVALENT = {
 ('mattpocock/skills','ask-matt'): '已安装同名技能',
 ('mattpocock/skills','code-review'): '已安装同名技能',
 ('mattpocock/skills','codebase-design'): '已安装同名技能',
 ('mattpocock/skills','diagnosing-bugs'): '已安装同名技能',
 ('mattpocock/skills','domain-modeling'): '已安装同名技能',
 ('mattpocock/skills','grill-with-docs'): '已安装同名技能',
 ('mattpocock/skills','implement'): '已安装同名技能',
 ('mattpocock/skills','implement-spec'): '已安装同名技能',
 ('mattpocock/skills','improve-codebase-architecture'): '已安装同名技能',
 ('mattpocock/skills','pr'): '已安装同名技能',
 ('mattpocock/skills','prototype'): '已安装同名技能',
 ('mattpocock/skills','research'): '已安装同名技能',
 ('mattpocock/skills','retro'): '已安装同名技能',
 ('mattpocock/skills','setup-matt-pocock-skills'): '已安装同名技能（本页已加载）',
 ('mattpocock/skills','tdd'): '已安装同名技能',
 ('mattpocock/skills','to-spec'): '已安装同名技能',
 ('mattpocock/skills','to-tickets'): '已安装同名技能',
 ('mattpocock/skills','triage'): '已安装同名技能',
 ('mattpocock/skills','wayfinder'): '已安装同名技能',
 ('mattpocock/skills','wizard'): '已安装同名技能',
 ('mattpocock/skills','git-guardrails-claude-code'): '已安装同名技能',
 ('mattpocock/skills','migrate-to-shoehorn'): '已安装同名技能',
 ('mattpocock/skills','scaffold-exercises'): '已安装同名技能',
 ('mattpocock/skills','grill-me'): '已安装同名技能',
 ('mattpocock/skills','grilling'): '已安装同名技能',
 ('mattpocock/skills','handoff'): '已安装同名技能',
 ('mattpocock/skills','teach'): '已安装同名技能',
 ('mattpocock/skills','to-questionnaire'): '已安装同名技能',
 ('mattpocock/skills','wait-what'): '已安装同名技能',
 ('mattpocock/skills','writing-for-agents'): '已安装同名技能',
 ('anthropics/skills','skill-creator'): '已有内置同名入口',
 ('anthropics/skills','docx'): '已有内置同类（workbuddy-docx）',
 ('anthropics/skills','pptx'): '已有内置同类（workbuddy-pptx）',
 ('anthropics/skills','pdf'): '已有内置同类（workbuddy-pdf）',
 ('anthropics/skills','xlsx'): '已有内置同类（workbuddy-sheetagent）',
}

def classify(name, desc, source_hint=''):
    blob = (name + ' ' + desc + ' ' + source_hint).lower()
    cat = '工程研发'
    for c, pat in CAT_RULES:
        if re.search(pat, blob, re.I):
            cat = c
            break
    group = 'engineering'
    for g, pat in GROUP_RULES:
        if re.search(pat, blob, re.I):
            group = g
            break
    scenes = [s for s, pat in SCENE_RULES.items() if re.search(pat, blob, re.I)]
    return cat, group, scenes

skills = []
seen_local = set()

for item in local:
    name = item['name'] or item['folder']
    seen_local.add(name.lower())
    desc = item['description'] or '（本地 SKILL.md 未提供 description 字段，请查看正文）'
    cat, group, scenes = classify(name, desc)
    # Explicit corrections for ambiguous local skills
    if item['folder'] == 'web-design-motion-system': cat, group = '网页与设计', 'web_design'
    if item['folder'] == 'awesome-design-md': cat, group = '网页与设计', 'web_design'
    if item['folder'] == 'game-anything__skillhub': cat, group = '游戏与 3D', 'engineering'
    if item['folder'] == 'handcraft-3d-studio': cat, group = '游戏与 3D', 'web_design'
    if item['folder'] == 'craft-anything': cat, group, scenes = '复刻与逆向', 'video_remake', ['复刻工具']
    if item['folder'] in ('rea-video','popost'): cat, group = '复刻与逆向', 'video_remake'
    if item['folder'] == 'videodownload': scenes = ['视频']
    skills.append({
        'id': 'local/' + item['folder'],
        'name': name,
        'status': 'installed',
        'statusLabel': '已安装',
        'category': cat,
        'group': group,
        'scenes': scenes,
        'desc': desc,
        'summary': SUMMARY.get(name, ''),
        'source': '~/.workbuddy/skills/' + item['folder'] + '/SKILL.md',
        'url': '',
        'install': '',
        'lines': item['lines'],
        'note': '',
    })

for name, summary, cat, cat_label in BUILTIN:
    _, group, scenes = classify(name, summary)
    if name == 'workbuddy-html': cat, group, scenes = '网页与设计', 'web_design', ['网页','复刻工具']
    if name in ('workbuddy-pptx','workbuddy-docx','workbuddy-pdf','workbuddy-sheetagent','workbuddy-xmind','workbuddy-office-routing','workbuddy-local-office-edit'):
        cat, group, scenes = 'PPT 与文档', 'ppt_doc', ['PPT']
    if name == 'library': cat, group, scenes = '知识与阅读', 'knowledge', []
    if name in ('cloud-service','发布为应用','mini-program-development'): cat, group, scenes = '网页与设计', 'web_design', ['网页']
    if name in ('remotion-docs-skill','jicheng-remotion-docs','buddy-multimodal-generation'): cat, group, scenes = '视频与音频', 'video_gen', ['视频']
    if name == 'tdoc-orchestrator' or 'tencent' in name: cat, group, scenes = 'PPT 与文档', 'ppt_doc', ['PPT']
    skills.append({
        'id': 'builtin/' + name,
        'name': name,
        'status': 'builtin',
        'statusLabel': '内置/插件',
        'category': cat_label,
        'group': group,
        'scenes': scenes,
        'desc': summary,
        'summary': summary,
        'source': 'WorkBuddy 内置/连接器技能目录',
        'url': '',
        'install': '',
        'lines': 0,
        'note': '由当前会话技能目录提供，非本地 ~/.workbuddy/skills 文件',
    })

# Verified SKILL.md counts from GitHub git tree API (2026-12-27).
TRUE_TREE_COUNTS = {
 'anthropics/skills':20,'mattpocock/skills':39,'obra/superpowers':15,'vercel-labs/agent-skills':9,
 'Vincentwei1021/video-shotcraft':1,'nextlevelbuilder/ui-ux-pro-max-skill':13,'Leonxlnx/taste-skill':17,
 'heydamir/unslop':1,'kaankiziltug/logo-design-skill':1,'garrytan/gstack':77,'colbymchenry/codegraph':2,
 'anysearch-ai/anysearch-skill':1,'trailofbits/skills':100,'0xS4N4TG/papercut-explainer':9,
 'ComposioHQ/awesome-claude-skills':864,'heygen-com/hyperframes':30,
}

gh_skill_count = 0
gh_uninstalled = 0
repo_stats = []
for repo, data in gh.items():
    meta = data.get('meta', {})
    all_skills = data.get('skills', [])
    cap = GITHUB_CAPS.get(repo, len(all_skills))
    selected = all_skills[:cap]
    repo_installed = 0
    included = 0
    for s in selected:
        p = s.get('path', '')
        sname = s.get('name') or (p.split('/')[-2] if '/' in p else p)
        desc = s.get('description') or ''
        if desc.startswith('FETCH_ERR') or not desc:
            continue  # Only catalog entries with a verified official description.
        equiv = ALREADY_EQUIVALENT.get((repo, sname), '')
        if not equiv and sname.lower() in seen_local:
            equiv = '已安装同名技能'
        if equiv: repo_installed += 1
        cat, group, scenes = classify(sname, desc, repo)
        if repo == 'mattpocock/skills' and '/in-progress/' in p:
            cat, group = '工程研发', 'engineering'
        if repo == 'obra/superpowers':
            cat, group = '工程研发', 'engineering'
        if repo == 'Vincentwei1021/video-shotcraft': cat, group, scenes = '视频与音频', 'video_remake', ['视频','复刻工具']
        if repo == '0xS4N4TG/papercut-explainer': cat, group, scenes = '视频与音频', 'video_remake', ['视频','复刻工具']
        if repo == 'heygen-com/hyperframes': cat, group, scenes = '视频与音频', 'video_remake', ['视频','复刻工具']
        if repo == 'nextlevelbuilder/ui-ux-pro-max-skill': cat, group, scenes = '网页与设计', 'web_design', ['网页']
        if repo in ('Leonxlnx/taste-skill','heydamir/unslop','kaankiziltug/logo-design-skill'):
            cat, group, scenes = '网页与设计', 'web_design', ['网页']
        if repo == 'colbymchenry/codegraph': cat, group, scenes = '工程研发', 'engineering', []
        if repo == 'anysearch-ai/anysearch-skill': cat, group, scenes = '知识与阅读', 'knowledge', []
        url = f"https://github.com/{repo}/blob/main/{p}"
        skills.append({
            'id': 'gh/' + repo + '/' + p,
            'name': sname,
            'status': 'github',
            'statusLabel': 'GitHub 未安装' if not equiv else 'GitHub · ' + equiv,
            'category': cat,
            'group': group,
            'scenes': scenes,
            'desc': desc,
            'summary': '',
            'source': f'GitHub: {repo} · {p}',
            'url': url,
            'install': f'npx skills add {repo} --skill {sname} -g -y',
            'lines': s.get('lines', 0),
            'note': '' if not equiv else equiv,
        })
        gh_skill_count += 1
        included += 1
        if not equiv: gh_uninstalled += 1
    repo_stats.append({
        'repo': repo, 'stars': meta.get('stars'), 'license': meta.get('license'),
        'pushed_at': (meta.get('pushed_at') or '')[:10],
        'total_skills': len(all_skills) if data.get('full_tree') else TRUE_TREE_COUNTS.get(repo, len(all_skills)), 'listed_skills': included,
        'installed_or_equiv': repo_installed, 'url': meta.get('url') or f'https://github.com/{repo}',
        'description': meta.get('description') or '',
    })

# --------------------------- Comparison tables ---------------------------
COMPARISONS = [
 {
  'id':'video_gen','title':'A · AI 视频生成与模板化渲染','group':'video_gen',
  'lead':'这一组解决「从文本/图片到成片」的生成问题。差异在于输出可控性、是否依赖外部模型 API、以及是否需要逐帧确定性渲染。',
  'columns':['技能','状态','定位与输入 → 输出','核心方法','边界与成本'],
  'rows':[
   ['seedance-2-0','已安装','裸接口级 Seedance 2.0 生成器；文本/图片/参考素材 → 广告、短剧、带货视频','覆盖公开模式与全部调用参数','依赖 Seedance 接口与计费；适合复杂参考控制'],
   ['agnes-video-flash','已安装','Agnes Video 2.5 Flash；文本/首尾帧/图音参考 → 视频','通过 Agnes AI API 调用单一 Flash 模型','依赖 Agnes API；首帧/尾帧控制明确'],
   ['infimind-video-generation','已安装','预检 + 费用授权 + 任务跟踪；多模态素材 → 视频','先查能力与费用、用户确认后再提交生成','带单独费用授权闸门；适合合规流程'],
   ['jisu-image-video-skill','已安装','极速 AI 生图/改图/生视频；文字或参考素材 → 图片或视频','图片 Auto 路由，视频先查实时能力与价格','需要在线模型与额度；一技能覆盖图文视频'],
   ['ai-video-drama-workbench','已安装','中文短剧带货端到端；题材 → 剧本/角色/分镜/成片','脚本、资产库、Seedance 提示词、音画合成','流程最长、环节最多；适合连续剧情内容'],
   ['html-explainer','已安装','主题 → 讲解/科普 MP4（含配音与词级硬字幕）','HTML/CSS/GSAP + 确定性逐帧渲染 + 23 种模板','不依赖视频大模型；复杂但音画同步可控'],
   ['daily-news-flash-video','已安装','当日新闻要点 → 60 秒竖屏/横屏速递成片','WebSearch → Remotion → 神经语音 → BGM → ffmpeg','面向每日复用；强依赖搜索与本地渲染环境'],
   ['cinetic / cinetic-studio','已安装','brief 或参考片 → 广告、动效、动态排版、VFX','Cinetic Remotion kit；节奏、动效、母版校验','偏专业动效与审片；需要 Remotion 工程基础'],
   ['video-shotcraft','GitHub 未安装','产品宣传片 → 可编辑 Remotion 电影级成片','124 张镜头配方卡 + 150 个动效预览 + 剪映导出','需单独安装并配合 Remotion；适合产品广告'],
   ['papercut-explainer','GitHub 未安装','竖屏剪纸风讲解短片','9 个 Agent Skills + Remotion 库（据仓库简介，未逐项核验 SKILL.md）','风格垂直；适合特定视觉语言'],
  ],
  'takeaway':'选型判断（整理）：要「模型生成的真实运动」选 seedance-2-0 / agnes-video-flash / infimind；要「文字与数据精确同步、可反复修改」选 html-explainer / cinetic / daily-news-flash-video；要「连续剧情带货」用 ai-video-drama-workbench。'
 },
 {
  'id':'video_post','title':'B · 配音、口型与后期封装','group':'video_post',
  'lead':'这一组不负责生成画面，而是补齐声音、口型、字幕与封装环节，常与 A 组或 C 组串联使用。',
  'columns':['技能','状态','解决的具体问题','技术路线','适用场景'],
  'rows':[
   ['voicestudio','已安装','语音生成、转写、配音/旁白自动化','VoiceStudio REST API / MCP','需要保存音色与批量配音'],
   ['rhubarb-lip-sync','已安装','从录音提取 viseme 口型时间轴','本地 Rhubarb Lip Sync 1.14.0 CLI','2D 角色动画口型；不用于真人视频逐像素对口型'],
   ['wav2lip','已安装','让照片/视频按配音说话','本地 PyTorch CPU + 预训练权重','真人脸部视频对口型与配音修复'],
   ['realperson-anim-video','已安装','现成真人肖像 → 会说话的真人动画','程序化唇形/表情/运镜 + Edge TTS + 本地渲染','零积分快速出样片，不生成新人脸'],
   ['h3-prompt-writing','已安装','把多模态需求改写为 H3 视频提示词','T2VA/I2VA/FL2VA/L2VA/Ref2VA 结构与音景定义','使用 MiniMax H3 之前的提示词结构化'],
   ['videodownload','已安装','视频素材获取','素材下载','素材准备与参考片收集'],
  ],
  'takeaway':'选型判断（整理）：2D 动画口型用 rhubarb-lip-sync，真人口型用 wav2lip；若想完全零积分且已有主持人素材，realperson-anim-video 是更短的路径。'
 },
 {
  'id':'video_remake','title':'C · 视频逆向、复刻与二创工具','group':'video_remake',
  'lead':'这一组面向「给一条参考视频，问怎么做的、怎么复刻」。它们既是分析器，也是把参考配方固化成可复用流程的生成器。',
  'columns':['技能','状态','输入 → 输出','复刻粒度','典型用法'],
  'rows':[
   ['rea-video','已安装','参考视频 → 逐镜头制作拆解 + 可执行复刻方案','实拍/AI/3D/2D/代码渲染判定、后期叠加层、音轨节奏','先判断「是不是 AI、用了什么素材」，再决定复刻路线'],
   ['popost','已安装','参考链接/本地素材/brief → 视频复刻或社媒图文帖','视频 remake、单图/轮播、可编辑画布与灵感库','跨平台社媒内容二创（TikTok、小红书、抖音、B 站等）'],
   ['mower-ear-bilingual-video','已安装','动画短片 →「磨耳英语」双语字幕学习视频','逐句双语字幕 + CEFR 角标 + 画中画 + 垫底音乐','现成素材二创与 AI 从零生成两条路线'],
   ['pixar-kids-english-anime','已安装','参考动画 → 皮克斯风 3D 儿童英语动画','逆向拆解 → 角色设定 → 逐镜生成 → 配音与双语字幕','儿童英语启蒙类批量内容'],
   ['short-video-dialogue','已安装','参考教学视频 → 真人情景英语短剧','剧集 JSON、双语 SRT、词卡、分镜表与成片','双语情景对话与动作表情同步'],
   ['craft-anything','已安装','已发布软件/包/网页 → 证据驱动的功能逆向报告','brief、计划、假设、发现与交接持久化','复刻工具/产品机制，而非仅复刻视频'],
   ['hyperframes','GitHub 未安装','素材 + HTML → 由编码 Agent 剪辑的 MP4','开源 AI 视频编辑器（HeyGen）','代码化剪辑与 remake'],
  ],
  'takeaway':'选型判断（整理）：复刻视频先跑 rea-video 做逐镜拆解，再按拆出的类型分发——英语教学找 mower-ear / short-video-dialogue，3D 动画找 pixar-kids-english-anime，社媒同款找 popost；复刻软件功能则用 craft-anything。'
 },
 {
  'id':'copy','title':'D · 文案写作、润色与提示词优化','group':'copy',
  'lead':'这一组处理「文字本身」：从模糊需求到精确提示词，从 AI 腔到自然表达，以及品牌语气与内部沟通规范。',
  'columns':['技能','状态','功能定位','输入 → 输出','与同类差异'],
  'rows':[
   ['humanizer-pro-zh','已安装','深度去 AI 味（中文为主）','AI 文本 → 去除虚空打靶、过度对仗、生硬排比后的自然叙述','偏「重写语言质感」，克制机械结构'],
   ['humanizer-studio','已安装','多语种文本人化工作室','中/繁/英/日 AI 文本 → AI 腔检测 + 人化改写建议','支持多语种与检测报告，适合跨语言文案'],
   ['prompt-optimizer','已安装','提示词精确化','模糊请求 → 3300+ 模板匹配或 LLM 元提示改写后的提示词','作用于「生成之前」，需显式开启'],
   ['h3-prompt-writing','已安装','MiniMax H3 视频提示词结构化','多模态需求 → H3 专用结构与音景描述','面向视频模型，不是通用写作'],
   ['writing-for-agents','已安装','面向 Agent 的文档写作规范','技能/AGENTS.md/CLAUDE.md 草稿 → 规范化文档','面向工程文档与技能文件'],
   ['brand-guidelines','GitHub 未安装','品牌视觉与语气规范','品牌约束 → 统一的表达与视觉设计准则','Anthropic 官方示例，偏品牌一致性'],
   ['internal-comms','GitHub 未安装','内部沟通文档','主题/要点 → 符合规范的内部沟通稿','Anthropic 官方示例，偏企业沟通'],
   ['doc-coauthoring','GitHub 未安装','协作式文档共创','文档主题 → 经协作流程打磨的文档','Anthropic 官方示例，偏长文档流程'],
  ],
  'takeaway':'选型判断（整理）：中文成稿去机械感选 humanizer-pro-zh，多语种或需要先诊断 AI 腔选 humanizer-studio；生成质量差先跑 prompt-optimizer，而不是事后改写。'
 },
 {
  'id':'ppt_doc','title':'E · PPT、Word、PDF 与 OCR 转换','group':'ppt_doc',
  'lead':'这一组覆盖文档的输入与输出两端：新建演示文稿/Word、把图片或扫描件还原为可编辑对象、以及纯本地 OCR。',
  'columns':['技能','状态','主要能力','输入 → 输出','隐私/依赖特征'],
  'rows':[
   ['workbuddy-pptx','内置/插件','专业 PowerPoint 创建、理解与编辑','主题/大纲/材料 → .pptx；或读改既有 PPT','WorkBuddy 内置'],
   ['image-to-editable-ppt','已安装','图片/PDF 页 → 高保真原生可编辑 PPT','幻灯片图片或 PDF 页 → 独立对象 + 结构校验','强调对象级还原与校准'],
   ['workbuddy-docx / minimax-docx','内置 + 已安装','Word 文档创作、读取、编辑与美化','材料/指令 → .docx','内置路由 + 本地技能并存'],
   ['scan-pdf-to-docx','已安装','扫描版公文还原为可编辑 Word','扫描 PDF/截图 → 公文版式 .docx + 预览','含视觉逐页转录，注意积分上限设置'],
   ['pdf-local-ocr','已安装','扫描 PDF → 可检索双层 PDF','图片型 PDF → 带文字层 PDF','纯本地、零 token'],
   ['local-ocr','已安装','本地离线中英文 OCR','图片/扫描件/文件夹 → 文本','完全离线不上传；首次需部署 RapidOCR'],
   ['image-ocr / pdf-text-extractor','已安装','云端双后端图片 OCR / 文本型 PDF 提取','图片或 PDF → 文本/Markdown/JSON','image-ocr 用腾讯云/阿里云；pdf-text-extractor 全程本地'],
   ['anthropics pptx / docx / xlsx / pdf','GitHub 未安装','Anthropic 官方文档技能套件','对应 Office/PDF 文件的创建与解析','已有 WorkBuddy 内置同类，通常无需重复安装'],
  ],
  'takeaway':'选型判断（整理）：从零做 PPT 用内置 workbuddy-pptx；把已有幻灯片或 PDF 翻成可编辑 PPT 用 image-to-editable-ppt；涉密扫描件优先 local-ocr / pdf-local-ocr，避免云端上传。'
 },
 {
  'id':'web_design','title':'F · 网页设计、动效与设计系统','group':'web_design',
  'lead':'这一组提供「怎么好看」的规范与素材：品牌 DESIGN.md、动效提示词、风格模板，以及面向数据看板/工作台的内置构建能力。',
  'columns':['技能','状态','核心资产','适用场景','与其他技能关系'],
  'rows':[
   ['fashion-web-design','已安装','16 项动效提示词 + 四层设计理念 + 7 大资源站 + 54 套品牌 DESIGN.md','高级感/时尚感落地页、官网、看板','与 web-design-system 高度重叠，内容更全'],
   ['web-design-system','已安装','16 项核心动效提示词 + 设计分层与资源入口','网页/落地页/作品集设计提示','fashion-web-design 的提示词引擎子集'],
   ['web-design-motion-system','已安装','动效系统专项（本地元数据未完整填写）','动效细化','建议先读 SKILL.md 正文确认覆盖范围'],
   ['awesome-design-md','已安装','54 份真实品牌 DESIGN.md','按 Vercel/Stripe/Linear/Notion 等品牌风格生成 UI','偏「设计令牌参考」，可直接作规范文件'],
   ['workbuddy-html','内置/插件','数据工作台、实时看板、收集表与同款复刻','数据驱动页面与页面克隆','偏「功能实现」，与上述「视觉规范」互补'],
   ['cloud-service / 发布为应用','内置/插件','托管后端与线上发布','需要存储、登录或分享链接的页面','页面从本地原型走向在线交付'],
   ['frontend-design / theme-factory / canvas-design','GitHub 未安装','Anthropic 官方前端与视觉设计技能','前端界面、主题、画布设计','可作为视觉规范的补充来源'],
   ['ui-ux-pro-max / taste-skill / unslop','GitHub 未安装','UI/UX 智能、审美方向与去 AI 味界面修复','避免通用 AI 页面感','与 fashion-web-design 目标重叠，可择优安装'],
   ['logo-design','GitHub 未安装','Logo 设计原则、流程、SVG 工艺与 1400+ 参考库','品牌标识设计','本地无同类专项技能'],
  ],
  'takeaway':'选型判断（整理）：本地已安装的三套设计技能（fashion-web-design / web-design-system / awesome-design-md）高度重叠，建议以 fashion-web-design + awesome-design-md 为主，无需再装同类 GitHub 设计提示词包；需要数据交互与发布时用 workbuddy-html + cloud-service + 发布为应用。'
 },
 {
  'id':'engineering','title':'G · 工程流程与研发方法论','group':'engineering',
  'lead':'本地已完整安装 Matt Pocock 工程技能族的稳定集（30 个）与 ponytail 家族（6 个），并另有 superpowers 总入口。下表给出核心链路与主要竞品对照。',
  'columns':['技能/家族','状态','定位','解决的问题','与其他体系差异'],
  'rows':[
   ['setup-matt-pocock-skills','已安装（本页已加载）','每仓库一次性 bootstrap','绑定 issue tracker、triage 标签与 GLOSSARY/ADR 布局','to-spec / to-tickets / triage 的前置依赖'],
   ['ask-matt → grilling → to-spec → to-tickets','已安装','对齐 → 规格 → 工单主链','先钉死需求，再拆成自包含纵向切片','小、可改编、可组合，无总控流程'],
   ['implement / implement-spec + tdd + code-review','已安装','单工单或整图并行实施','逐张清空上下文，或子 Agent worktree 并行','implement 与 implement-spec 不要同时启用'],
   ['diagnosing-bugs / domain-modeling / codebase-design','已安装','诊断与词汇底座','先有红色反馈环再推断；统一领域与深模块词汇','可作为单点能力独立使用'],
   ['ponytail 家族（6 个）','已安装','最小完整改动','压实现代码量与过度设计','与 Matt Pocock 压「对齐与反馈环」互补'],
   ['superpowers','已安装','重流程交付方法论','头脑风暴、计划、强制 TDD、子代理评审、合并','比 Matt Pocock 更强制、流程更重'],
   ['obra/superpowers 子技能（15 个）','GitHub 未安装','上游逐项子技能','brainstorming、writing-plans、systematic-debugging 等','本地已有中文汇总入口 superpowers，可按需逐项安装'],
   ['mattpocock/skills in-progress（9 个）','GitHub 未安装','上游实验技能','claude-handoff、software-factory、writing-* 等','接口可能变化，不建议硬依赖'],
   ['garrytan/gstack','GitHub 未安装','可信任的代码交付与评审','review、QA、破坏性命令护栏、带证据 PR','偏 PR 证据与 QA 护栏'],
   ['colbymchenry/codegraph','GitHub 未安装','预索引代码知识图谱','更少 token、更少工具调用的代码检索','与 domain-modeling 的「语言层」不同，属检索层'],
  ],
  'takeaway':'选型判断（整理）：中型以上需求走 ask-matt → grilling → to-spec → to-tickets → implement；日常小改动只需 ponytail + tdd + code-review；比「强制管线」更看重控制权时选 Matt Pocock，反之选 superpowers。'
 },
 {
  'id':'automation','title':'H · 本地模型、积分与日常自动化','group':'automation',
  'lead':'这一组与个人本机环境和 WorkBuddy 账户体系强相关，包含离线推理、零积分生图与每日积分领取。',
  'columns':['技能','状态','用途','执行方式','注意事项'],
  'rows':[
   ['workmummy','已安装','本机离线大模型服务与全生命周期管理','Ollama 部署、下载/更新/卸载、模型池与悬浮助手','涉及本机服务与配置写入'],
   ['local-model-check','已安装','判断开源模型能否在本机跑并协助部署','魔搭权重查询 + 硬件探测 + 部署说明','先给结论，用户点头后再安装'],
   ['zimage-local-gen','已安装','本机零积分生图（Z-Image Turbo + ComfyUI）','本地 ComfyUI 出图','避开积分消耗、可商用无水印'],
   ['workbuddy-daily-rewards-auto','已安装','零参数跑完 WorkBuddy 每日积分','签到、旅行、成长中心、兑换、抽奖','适合定时任务'],
   ['buddy-daily-routine','已安装','派喵旅行 + 加油站签到两项独立任务','内置 WBIPC 客户端，各自独立会话','任一失败不影响另一项'],
   ['ai-credit-daily','已安装','19 个 AI 平台免费额度与积分节奏管理','待领清单、按清零紧急度排序、打卡报告','不索取、不存储账号密码，不模拟点击'],
   ['kouzi-buddy-points','已安装','积分提醒与连续签到追踪','提醒 + 打卡 + 补登保护','仅提醒追踪，不逆向接口'],
  ],
  'takeaway':'选型判断（整理）：积分自动化存在多个重叠技能（workbuddy-daily-rewards-auto / buddy-daily-routine / buddy-gas-station-checkin / kouzi-buddy-points），建议固定选一个执行入口，避免同一天重复触发；离线生图优先 zimage-local-gen。'
 },
]

# --------------------------- Scene recipes ---------------------------
RECIPES = [
 {
  'id':'copy','title':'文案创作与去 AI 味','scene':'文案',
  'goal':'从模糊主题到可直接发布的自然中文文案',
  'steps':[
   ('1','prompt-optimizer','把模糊写作需求（受众、调性、长度、证据要求）改写成可执行提示词','"把『帮我写一篇产品介绍』优化成含受众、核心卖点、证据要求与篇幅约束的提示词"'),
   ('2','@skill:humanizer-pro-zh 或 @skill:humanizer-studio','对初稿做 AI 腔诊断与重写，去除虚空打靶、过度对仗与模板排比','"用 humanizer-pro-zh 改写下面这段文案，去掉『不是…而是…』与空洞排比，保留信息密度"'),
   ('3','@skill:writing-for-agents（可选）','若产出是给 Agent 读的规范/技能文档，再按面向 Agent 的写作规范校准','"按 writing-for-agents 规范整理这份技能说明"'),
  ],
  'github':'可选补充：anthropics/skills 的 brand-guidelines（品牌语气）、internal-comms（内部沟通）、doc-coauthoring（长文档共创）。',
  'note':'上述组合属于使用建议（基于各技能官方描述整理），非官方强制流程。'
 },
 {
  'id':'video','title':'短视频 / 讲解片生产','scene':'视频',
  'goal':'按内容类型选择生成、模板渲染或真人动画路线，并补齐配音与字幕',
  'steps':[
   ('1','路由判断','真实运动画面走模型生成；数据/知识讲解走确定性渲染；已有主持人素材走程序化真人动画','"我要做一条 60 秒产品讲解视频，先判断该用哪条视频路线"'),
   ('2','@skill:seedance-2-0 / @skill:agnes-video-flash / @skill:infimind-video-generation','模型生成路线：按接口能力生成文生/图生/首尾帧/参考视频；infimind 带独立费用授权闸门','"用 seedance-2-0 生成 5 秒产品特写，首尾帧参考见附件"'),
   ('3','@skill:html-explainer / @skill:daily-news-flash-video','确定性渲染路线：HTML/CSS/GSAP 或 Remotion 逐帧出片，配音与词级硬字幕同步','"用 html-explainer 把这份数据报告做成 60 秒科普视频"'),
   ('4','@skill:voicestudio + @skill:rhubarb-lip-sync / @skill:wav2lip','配音与口型：2D 动画用 rhubarb-lip-sync 出 viseme 时间轴；真人口型用 wav2lip','"给这条 2D 动画生成口型时间轴并合成配音"'),
  ],
  'github':'可选补充：Vincentwei1021/video-shotcraft（产品宣传片镜头配方）、0xS4N4TG/papercut-explainer（竖屏剪纸讲解）、heygen-com/hyperframes（代码化剪辑）。',
  'note':'模型生成类技能通常涉及 API 额度或单独费用授权；本地渲染类技能依赖 ffmpeg / Remotion / Python 等环境。'
 },
 {
  'id':'ppt','title':'PPT 与文档交付','scene':'PPT',
  'goal':'从零生成演示文稿，或把已有图片/扫描件还原为可编辑文件',
  'steps':[
   ('1','@skill:workbuddy-pptx（内置）','从主题、大纲或参考材料新建 .pptx；或阅读、修改既有 PPT','"根据这份调研材料生成一份 12 页的汇报 PPT"'),
   ('2','@skill:image-to-editable-ppt','若手里是幻灯片截图或 PDF 页，转为独立对象、原生可编辑的 PPT','"把这份 PDF 幻灯片转成可编辑 PPT，保留版式"'),
   ('3','@skill:local-ocr / @skill:pdf-local-ocr / @skill:scan-pdf-to-docx','扫描件按隐私要求选择：本地 OCR 出双层 PDF，或还原为公文版式 Word','"把这份扫描 PDF 做成本地可检索双层 PDF，不联网"'),
  ],
  'github':'可选补充：anthropics/skills 的 pptx / docx / xlsx / pdf；但 WorkBuddy 已有内置同类，通常无需重复安装。',
  'note':'涉密或敏感文档优先本地离线 OCR 路线。'
 },
 {
  'id':'web','title':'网页、看板与在线发布','scene':'网页',
  'goal':'兼顾视觉规范、数据交互与上线交付',
  'steps':[
   ('1','@skill:fashion-web-design + @skill:awesome-design-md','先定视觉规范：从 54 套品牌 DESIGN.md 中选风格，套用 16 项动效提示词','"按 Linear 风格做一个产品发布落地页，含玻璃质感与错落浮现"'),
   ('2','@skill:workbuddy-html（内置）','若是数据看板、收集表或工作台，用内置技能构建可交互页面','"做一个可筛选的技能清单数据看板"'),
   ('3','@skill:cloud-service（内置） + @skill:发布为应用（内置）','需要后端/存储/登录时接入托管云服务，再发布为在线链接','"给这个页面接入云数据库并发布分享链接"'),
  ],
  'github':'可选补充：frontend-design、theme-factory、web-artifacts-builder、webapp-testing、logo-design-skill；本地设计技能已覆盖大部分需求。',
  'note':'视觉规范类与功能实现类技能互补，建议「先规范、后实现、再发布」。'
 },
 {
  'id':'remake','title':'复刻 / 复刻工具','scene':'复刻工具',
  'goal':'把参考视频或已发布软件拆解为可执行的复刻方案',
  'steps':[
   ('1','@skill:rea-video','逐镜头判断实拍/AI/3D/2D/代码渲染、后期叠加层与音轨节奏，产出复刻方案','"拆解这条参考视频是怎么做的，给我可执行复刻方案"'),
   ('2','按类型分发复刻技能','英语双语动画 → mower-ear-bilingual-video；3D 儿童英语 → pixar-kids-english-anime；真人情景 → short-video-dialogue；社媒同款 → popost','"按磨耳英语的样式复刻这段动画，保留 CEFR 角标与双语字幕"'),
   ('3','@skill:craft-anything','若复刻对象是软件/工具/网页，则用证据驱动的功能逆向流程','"逆向分析这个工具的功能结构并输出实现要点"'),
   ('4','@skill:workbuddy-html（内置）或 @skill:ponytail','把复刻方案落成最小可用页面或工具实现','"按上述复刻方案先做一个最小可运行版本"'),
  ],
  'github':'可选补充：popost 的灵感库能力之外，hyperframes（remake）、video-shotcraft（镜头配方）、claude-code-best-practice 等可作参考。',
  'note':'复刻应限于自有素材、授权素材或学习研究方法，避免直接搬运他人受版权保护的内容。'
 },
]

CITATIONS = [
 'Anthropic. "Skills — Public Repository for Agent Skills." GitHub, https://github.com/anthropics/skills. Accessed 27 Dec. 2026.',
 'Pocock, Matt. "Skills For Real Engineers." GitHub, https://github.com/mattpocock/skills. Accessed 27 Dec. 2026.',
 'Superpowers Contributors. "obra/superpowers: An Agentic Skills Framework & Software Development Methodology." GitHub, https://github.com/obra/superpowers. Accessed 27 Dec. 2026.',
 'Vercel Labs. "vercel-labs/agent-skills." GitHub, https://github.com/vercel-labs/agent-skills. Accessed 27 Dec. 2026.',
 'Vincentwei1021. "video-shotcraft." GitHub, https://github.com/Vincentwei1021/video-shotcraft. Accessed 27 Dec. 2026.',
 'HeyGen. "heygen-com/hyperframes." GitHub, https://github.com/heygen-com/hyperframes. Accessed 27 Dec. 2026.',
 'NextLevelBuilder. "ui-ux-pro-max-skill." GitHub, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill. Accessed 27 Dec. 2026.',
 'Leonxlnx. "taste-skill." GitHub, https://github.com/Leonxlnx/taste-skill. Accessed 27 Dec. 2026.',
 'Heydamir. "unslop." GitHub, https://github.com/heydamir/unslop. Accessed 27 Dec. 2026.',
 'Kiziltug, Kaankiziltug. "logo-design-skill." GitHub, https://github.com/kaankiziltug/logo-design-skill. Accessed 27 Dec. 2026.',
 'Tan, Garry. "garrytan/gstack." GitHub, https://github.com/garrytan/gstack. Accessed 27 Dec. 2026.',
 'McHenry, Colby. "colbymchenry/codegraph." GitHub, https://github.com/colbymchenry/codegraph. Accessed 27 Dec. 2026.',
 'AnySearch AI. "anysearch-ai/anysearch-skill." GitHub, https://github.com/anysearch-ai/anysearch-skill. Accessed 27 Dec. 2026.',
 'Trail of Bits. "trailofbits/skills." GitHub, https://github.com/trailofbits/skills. Accessed 27 Dec. 2026.',
 '0xS4N4TG. "papercut-explainer." GitHub, https://github.com/0xS4N4TG/papercut-explainer. Accessed 27 Dec. 2026.',
 'Composio. "ComposioHQ/awesome-claude-skills." GitHub, https://github.com/ComposioHQ/awesome-claude-skills. Accessed 27 Dec. 2026.',
 'Linkly AI. "Awesome Claude Skills 和 Awesome Agent Skills:GitHub 上 7 个合集对比." Linkly AI Blog, 5 Dec. 2026, https://linkly.ai/blog/zh/awesome-claude-skills.',
 'WorkBuddy. "Agent Skills Catalog." Local session skill inventory, 27 Dec. 2026.',
]

BUNDLES = [
 {
  'id':'remake','tag':'协同链路 01','title':'视频逆向 → 复刻 → 音画合成',
  'synergy':'先用 rea-video 判定逐镜素材与后期层，再按拆出的类型分发到复刻流水线，最后补齐口型与配音，避免一上来就盲目生成。',
  'chain':['rea-video','mower-ear-bilingual-video','rhubarb-lip-sync','wav2lip','voicestudio'],
  'install':[],
 },
 {
  'id':'web','tag':'协同链路 02','title':'视觉规范 → 交互实现 → 上线',
  'synergy':'设计技能负责令牌与动效语言，workbuddy-html 负责可交互页面，云服务与发布技能完成数据持久化与分享，三段之间不重复造轮子。',
  'chain':['fashion-web-design','awesome-design-md','workbuddy-html','cloud-service','发布为应用'],
  'install':[],
 },
 {
  'id':'copy_video','tag':'协同链路 03','title':'提示词 → 文案人化 → 讲解片',
  'synergy':'prompt-optimizer 先把需求钉死，humanizer-pro-zh 去掉机械腔，html-explainer 用确定性逐帧渲染保证字幕与配音同步。',
  'chain':['prompt-optimizer','humanizer-pro-zh','html-explainer','voicestudio'],
  'install':[],
 },
 {
  'id':'ppt','tag':'协同链路 04','title':'扫描件 / 图片 → 可编辑文档',
  'synergy':'涉密扫描件走本地 OCR，不联网；已有幻灯片图片走对象级还原；从零新建则直接调用内置 PPT 技能。',
  'chain':['local-ocr','pdf-local-ocr','image-to-editable-ppt','scan-pdf-to-docx','workbuddy-pptx'],
  'install':[],
 },
 {
  'id':'eng','tag':'协同链路 05','title':'对齐 → 规格 → 工单 → 测试交付',
  'synergy':'setup-matt-pocock-skills 先绑定仓库，ask-matt 路由，grilling 钉死意图，to-spec / to-tickets 固化，implement 内部驱动 tdd 与 code-review。',
  'chain':['setup-matt-pocock-skills','ask-matt','grilling','to-spec','to-tickets','implement','tdd','code-review'],
  'install':[],
 },
 {
  'id':'github_pack','tag':'GitHub 一键装配','title':'视觉与镜头增强包（4 项未安装）',
  'synergy':'补齐本地尚未安装的官方前端设计、画布视觉与两款代码化视频技能，与本地 fashion-web-design / html-explainer 形成互补。',
  'chain':['frontend-design','canvas-design','video-shotcraft','motion-doctrine'],
  'install':[
   {'repo':'anthropics/skills','path':'skills/frontend-design/SKILL.md','name':'frontend-design'},
   {'repo':'anthropics/skills','path':'skills/canvas-design/SKILL.md','name':'canvas-design'},
   {'repo':'Vincentwei1021/video-shotcraft','path':'SKILL.md','name':'video-shotcraft'},
   {'repo':'heygen-com/hyperframes','path':'.agents/skills/motion-doctrine/SKILL.md','name':'motion-doctrine'},
  ],
 },
]

import i18n_en as I18N

i18n_data = {
 'ui': I18N.UI_EN,
 'categories': I18N.CATEGORY_EN,
 'comparison_titles': I18N.COMPARISON_TITLE_EN,
 'columns': I18N.COL_EN,
 'recipe_titles': I18N.RECIPE_TITLE_EN,
 'bundles': I18N.BUNDLES_EN,
 'cat_notes': I18N.CAT_NOTES_EN,
 'groups': I18N.GROUPS_EN,
 'scenes': I18N.SCENES_EN,
 'phrases': I18N.PHRASES_EN,
 'comparison_text': I18N.COMPARISON_TEXT_EN,
 'recipe_text': I18N.RECIPE_TEXT_EN,
}

data = {
 'meta': {
   'generated': '2026-12-27',
   'local_count': len(local),
   'builtin_count': len(BUILTIN),
   'github_listed': gh_skill_count,
   'github_uninstalled': gh_uninstalled,
   'total': len(skills),
   'repo_stats': repo_stats,
 },
 'categories': CATEGORY_ORDER,
 'group_names': GROUPS,
 'skills': skills,
 'comparisons': COMPARISONS,
 'recipes': RECIPES,
 'bundles': BUNDLES,
 'citations': CITATIONS,
 'i18n': i18n_data,
}

tpl = open(TEMPLATE, encoding='utf-8').read()
out_html = tpl.replace('__BOARD_DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
open(OUTPUT, 'w', encoding='utf-8').write(out_html)
print('WROTE', OUTPUT, os.path.getsize(OUTPUT), 'bytes; skills:', len(skills), 'github uninstalled:', gh_uninstalled)
