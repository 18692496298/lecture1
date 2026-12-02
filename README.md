# hello_world —— 我的第一个 Flutter 应用

移动应用软件开发实训 · 第 1 课 · 移动应用开发概述与 AI 增强开发环境

## 项目说明

这是使用 `flutter create hello_world` 生成的标准计数器示例应用。
点击右下角的加号按钮，屏幕中央的数字会 +1。

## 运行方法

```bash
# 进入工程目录
cd hello_world

# 拉取依赖（首次或 pubspec.yaml 变更后）
flutter pub get

# Web 端运行
flutter run -d chrome

# Windows 桌面运行
flutter run -d windows
```

## 多端运行截图

### Web 端（Chrome）

![Web 端运行截图](docs/web_run.png)

## 项目结构

```
hello_world/
├── lib/main.dart          # 应用入口 + 全部 UI（MyApp / MyHomePage）
├── pubspec.yaml           # 依赖与资源声明
├── web/                   # Web 平台工程
├── android/               # Android 平台工程
├── windows/               # Windows 桌面工程
└── docs/
    └── web_run.png        # Web 端运行截图
```

## Git 提交历史

```
commit 2 (docs): README + 进度报告 + 截图
commit 1 (feat): flutter create hello_world
```

## 检查点完成情况

| 检查点 | 状态 |
|--------|------|
| flutter doctor 全绿 | ✅ |
| Web 端运行 | ✅ |
| Git 提交 ≥ 2 次 | ✅ |
| README + docs/ 截图 | ✅ |
