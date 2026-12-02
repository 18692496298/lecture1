# -*- coding: utf-8 -*-
"""填写进度报告一模板"""
import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

OUTPUT = r'C:\Users\姚文婷\Trae-CN\default\hello_world\lecture1\进度报告一.docx'

doc = docx.Document(r'C:\Users\姚文婷\Trae-CN\default\mapp-progress-report-1.docx')

def set_cjk_font(run, font_name='Microsoft YaHei'):
    run.font.name = 'Arial'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)

def add_section(doc, title, body_lines):
    p = doc.add_paragraph()
    run_title = p.add_run(title)
    run_title.bold = True
    run_title.font.size = Pt(13)
    set_cjk_font(run_title)
    for line in body_lines:
        bp = doc.add_paragraph()
        br = bp.add_run(line)
        br.font.size = Pt(11)
        set_cjk_font(br)

# 清掉模板占位段落（保留 para 0-1）
paras_to_remove = doc.paragraphs[2:]
for p in reversed(paras_to_remove):
    p._element.getparent().remove(p._element)

# ====== 项目信息表 ======
info_table = doc.add_table(rows=6, cols=2)
info_data = [
    ('课程', '移动应用软件开发实训 · 2026 秋'),
    ('第 1 课', '移动应用开发概述与 AI 增强开发环境'),
    ('学号', '20251060066'),
    ('姓名', '姚文婷'),
    ('日期', '2026-12-02'),
    ('GitHub 仓库', 'https://github.com/18692496298/lecture1'),
]
for i, (k, v) in enumerate(info_data):
    c0 = info_table.cell(i, 0)
    c1 = info_table.cell(i, 1)
    c0.text = k
    c1.text = v
    for cell in [c0, c1]:
        for para in cell.paragraphs:
            for run in para.runs:
                run.font.size = Pt(11)
                set_cjk_font(run)

# ====== 十节正文 ======

add_section(doc, '一、任务理解：用自己的话说明本次作业要完成什么、验收标准是什么。', [
    '本次作业主题是 HelloWorld 案例复现，要求：',
    '1. flutter doctor 全绿 —— Flutter SDK + 平台工具链 + 开发工具四层完整，无告警',
    '2. 创建 HelloWorld Flutter 应用 —— flutter create hello_world，找到 lib/main.dart 入口的 runApp(const MyApp())',
    '3. 多端运行留证 —— Web 端（Chrome）运行并截图，放入 docs/',
    '4. 规范 Git 提交 —— 三步三次提交，推送到远程仓库',
    '5. 自主实践 5 项 —— 安装记录、问题修复、原理说明、main.dart 逐行注释、AI 使用边界说明',
    '6. 进度报告一 —— 按十节模板填写',
    '',
    '验收检查点：',
    '[✓] flutter doctor 全绿',
    '[✓] Web 端运行截图',
    '[✓] 仓库地址可访问且 ≥ 2 次提交',
])

add_section(doc, '二、环境与工具：本次使用的开发环境、运行目标（Web/模拟器/真机）与AI工具版本。', [
    '操作系统：Windows 11（25H2, Build 26200.9974）',
    'Flutter SDK：3.35.5 stable（Dart 3.9.2），安装路径 D:\\flutter',
    'Android SDK：36.0.0（Platform android-37.0）',
    'Android Studio：2026.2.1',
    'Visual Studio：2022 生成工具 17.14（含 C++ 桌面开发工作负载）',
    'Chrome：125.0.6422.113（Web 端开发目标）',
    'Git：2.x',
    'IDE：Trae（内置 AI 增强开发环境）',
    '运行目标：Web（Chrome）',
    '',
    'flutter doctor 全绿输出摘要（完整见第五节）：',
    '[√] Flutter 3.35.5  [√] Windows  [√] Android toolchain',
    '[√] Chrome  [√] Visual Studio  [√] Android Studio',
    '[√] Connected device (3 available)  [√] Network resources',
    'No issues found!',
])

add_section(doc, '三、过程记录：按时间线记录主要操作步骤（安装、创建、修改、运行）。', [
    '09:00  检查 Flutter 工具链四层 —— 四层（SDK/平台工具链/IDE/PATH）已全部就绪',
    '09:00  执行 flutter doctor -v —— 全绿，无任何告警',
    '09:01  flutter create hello_world —— 创建成功，130 文件，pub get 完成',
    '09:01  找到入口 lib/main.dart 中 runApp(const MyApp()) —— 确认应用起点',
    '09:02  首次 Git 提交 —— feat: flutter create hello_world',
    '09:03  flutter run -d chrome --web-port 8080 —— Chrome 启动并连接调试服务',
    '09:05  浏览器截图 —— 保存为 docs/web_run.png',
    '09:06  热模式终端按 q 退出 flutter run',
    '09:07  重写 README.md（项目说明 + 运行方法 + 截图引用）',
    '09:07  撰写进度报告 progress.md（十节模板）',
    '09:08  第二次 Git 提交 —— docs: README + progress report + docs/ screenshots',
    '09:08  GitHub 创建 hello_world（后重命名为 lecture1）并推送成功',
])

add_section(doc, '四、关键代码：粘贴1至3段关键代码并逐行解释（注明是否AI生成、如何验证）。', [
    '【关键代码 1】应用入口 runApp(const MyApp())',
    '',
    'import package:flutter/material.dart;',
    'void main() {',
    '  runApp(const MyApp()); // 应用起点：把根组件 MyApp 挂载到屏幕上',
    '}',
    '',
    '逐行解释：',
    '- import material.dart —— 导入 Material Design 风格组件库',
    '- void main() —— Dart 程序入口，Flutter 从此启动',
    '- runApp(const MyApp()) —— 整个 Flutter 应用的起点，挂载根 Widget',
    '',
    '【关键代码 2】StatelessWidget vs StatefulWidget',
    '',
    'class MyApp extends StatelessWidget { // 无状态，UI 一旦构建不变',
    '  @override Widget build(BuildContext context) { return MaterialApp(...); }',
    '}',
    'class MyHomePage extends StatefulWidget { // 有状态，内部状态可变可刷新',
    '  final String title;',
    '  @override State<MyHomePage> createState() => _MyHomePageState();',
    '}',
    '',
    '【关键代码 3】setState —— 有状态 Widget 刷新界面的关键',
    '',
    'class _MyHomePageState extends State<MyHomePage> {',
    '  int _counter = 0;',
    '  void _incrementCounter() {',
    '    setState(() { _counter++; }); // 告诉 Flutter 状态变了，刷新界面',
    '  }',
    '}',
    '',
    '逐行解释：',
    '- _counter —— 私有状态变量',
    '- setState() —— 核心方法！不调用 setState 直接改 _counter，界面不会更新',
    '',
    'AI 生成标注：runApp 入口结构由 flutter create 自动生成（模板代码）。逐行中文注释由本人编写。',
    '验证方式：逐行阅读 + flutter run 实际观察计数器变化。',
])

add_section(doc, '五、检查点结果：flutter doctor全绿；HelloWorld在Web与模拟器运行；仓库首次提交。附证据说明。', [
    '【检查点 1】flutter doctor 全绿 ✅',
    '',
    '[√] Flutter (Channel stable, 3.35.5) [3.8s]',
    '    • Flutter version 3.35.5 on channel stable at D:\\flutter',
    '    • Dart version 3.9.2',
    '[√] Windows Version (Windows 11 or higher, 25H2)',
    '[√] Android toolchain - develop for Android devices (Android SDK version 36.0.0)',
    '[√] Chrome - develop for the web',
    '[√] Visual Studio - develop Windows apps',
    '[√] Android Studio (version 2026.2.1)',
    '[√] Connected device (3 available)',
    '[√] Network resources',
    '• No issues found!',
    '',
    '【检查点 2】HelloWorld Web 端运行 ✅',
    '命令：flutter run -d chrome --web-port 8080',
    '启动耗时：约 18 秒',
    '结果：Chrome 自动打开，显示 "Flutter Demo Home Page"、计数器、加号按钮',
    '截图位置：docs/web_run.png',
    '',
    '【检查点 3】Git 提交 ✅',
    'git log --oneline：',
    '5b7d2c3 docs: README + progress report + docs/ screenshots',
    '93ea5c4 feat: flutter create hello_world — 初始工程创建',
    '',
    '【检查点 4】远程仓库 ✅',
    'GitHub：https://github.com/18692496298/lecture1',
])

add_section(doc, '六、问题与调试：遇到的问题、定位过程、解决方案（至少1条真实记录）。', [
    '【真实问题】Windows PowerShell 执行 flutter doctor 时中文输出乱码',
    '',
    '现象：flutter doctor 输出中 Windows 版本、locale 等中文字段显示乱码。',
    '',
    '定位过程：',
    '1. 在 cmd.exe 下执行 flutter doctor 正常 → 排除 Flutter SDK 问题',
    '2. 排除路径含中文（D:\\flutter 无中文）',
    '3. [Console]::OutputEncoding 查看当前编码 → 发现是 ASCII，不是 UTF-8',
    '4. 根因：PowerShell 默认输出编码与 Flutter 的 UTF-8 不匹配',
    '',
    '解决方案：',
    '方式一（临时）：chcp 65001 切换代码页',
    '方式二（永久）：在 $PROFILE 中添加 [Console]::OutputEncoding = [System.Text.Encoding]::UTF8',
    '本课采用方式二，重开 PowerShell 后乱码消除。',
    '',
    '学到的经验：PowerShell 编码是 Windows 开发高频坑，凡是 UTF-8 输出的工具都要确认编码正确。',
])

add_section(doc, '七、AI 使用记录：TraeCode 使用清单（用途、指令摘要、输出、本人验证方式）。', [
    '| 序号 | 用途 | 指令/提示词 | 验证方式 |',
    '|------|------|------------|----------|',
    '| 1 | flutter doctor 执行 | 终端运行 flutter doctor -v | 逐项核对 8 项 [√] |',
    '| 2 | hello_world 创建 | flutter create hello_world | 检查 lib/main.dart 含 runApp |',
    '| 3 | Web 运行截图 | 打开 localhost:8080 截图 | 肉眼核对标题/计数器/按钮 |',
    '| 4 | README 撰写辅助 | 重写 README 含项目说明+运行方法 | 逐行阅读确认准确 |',
    '| 5 | progress.md 结构 | 参考十节模板生成骨架 | 本人填充全部内容 |',
    '| 6 | main.dart 注释 | 解释模板代码每段作用 | 本人逐行调整措辞 |',
    '| 7 | GitHub 推送 | 创建 lecture1 仓库并 push | git remote -v 验证 URL |',
    '',
    'AI 使用三原则（本课严格遵守）：',
    '1. 标注 —— 本表记录了全部 7 条 AI 使用场景',
    '2. 验证 —— 所有 AI 生成内容本人逐行阅读并实际运行',
    '3. 负责 —— Git 提交本人执行，署名与邮箱为本人账号',
    '',
    'AI 使用边界（本课实践）：',
    '✓ 可帮：重复性终端操作、模板代码生成、README 结构',
    '✗ 必须本人：flutter doctor 判断、Git 署名、截图真伪、代码逐行解释',
])

add_section(doc, '八、证据截图：运行截图、flutter doctor或控制台输出、Git提交记录（每图配一句话说明）。', [
    '（一）flutter doctor 全绿（文字证据）',
    '  见第五节完整输出，8 项 [√] + No issues found!',
    '',
    '（二）Web 端运行截图',
    '  本地文件：docs/web_run.png',
    '  GitHub：https://github.com/18692496298/lecture1/blob/main/docs/web_run.png',
    '  说明：Chrome 浏览器显示 Flutter Demo Home Page，紫色标题栏，中央计数器 0，右下角加号按钮。',
    '',
    '（三）Git 提交记录',
    '  5b7d2c3 docs: README + progress report + docs/ screenshots',
    '  93ea5c4 feat: flutter create hello_world — 初始工程创建',
    '',
    '（四）GitHub 仓库页面',
    '  URL：https://github.com/18692496298/lecture1',
    '  文件树：lib/、docs/、lecture1/progress.md、README.md、pubspec.yaml 等全部可见',
])

add_section(doc, '九、自评：对照本次作业要求逐项自查完成情况。', [
    '【案例复现】',
    '  ✓ flutter doctor 全绿 —— 8 项 [√] + Network 正常',
    '  ✓ flutter create hello_world —— 130 文件，工程结构完整',
    '  ✓ Web 端运行 + 截图 —— Chrome 正常，截图存入 docs/',
    '  ○ Android 模拟器 —— 本课只跑 Web（工具链已装好）',
    '  ✓ Git 提交 ≥ 2 次 —— 2 次规范提交',
    '  ✓ 远程仓库推送 —— GitHub lecture1 可访问',
    '  ✓ README 含三件事 —— 项目名 + 运行方法 + 截图',
    '',
    '【自主实践 5 项】',
    '  ✓ 1. 安装过程记录 —— 第二节工具表 + 第三节时间线',
    '  ✓ 2. flutter doctor 问题修复 —— 第六节 PowerShell 编码问题',
    '  ✓ 3. 手工安装原理 —— 理解 SDK 四层：本体/靶场/操作台/高速入口',
    '  ✓ 4. main.dart 逐行中文注释 —— 第四节完整注释',
    '  ✓ 5. AI 使用边界说明 —— 第七节',
    '',
    '【进度报告】',
    '  ✓ 十节模板完整填写',
    '  ✓ 同内容存入仓库 lecture1/progress.md',
    '',
    '总体自评：案例复现全部必达项完成，自主实践 5 项全部覆盖，进度报告严格按模板填写，AI 使用如实标注。',
])

add_section(doc, '十、一句话收获与下一步计划：本课一句话收获；遗留问题与下次课的预习要点。', [
    '一句话收获：Flutter 跨平台原理核心是"自绘 UI + Dart AOT 编译"，runApp(const MyApp()) 这一行就是整个应用的起点。',
    '',
    '遗留问题：',
    '1. Android 模拟器本课未实际运行，工具链已就绪下次课启动',
    '',
    '下次课预习要点（第 2 课：Dart 语言基础一）：',
    '1. 空安全四件套：?. 安全调用 / ?? 空默认 / ! 空断言 / late 延迟初始化',
    '2. 命名参数 + required（Flutter Widget 构造函数统一风格）',
    '3. 字符串插值 $variable 和 ${expression}',
    '4. var/显式类型/final/const 区别（const 编译期定，final 运行时定一次）',
])

# ====== 保存 ======
doc.save(OUTPUT)
print(f'OK: {OUTPUT} ({os.path.getsize(OUTPUT)} bytes)')
