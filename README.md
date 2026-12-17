<p align="right">
  简体中文 | <a href="./README.en.md">English</a>
</p>

# Vibe Motion Collection

把 Vibe Motion 的渲染效果、完整工程和视频制作流程收进一个 AI Agent 技能。你描述想要的结果，Agent 只读取需要的那份指南，然后写出可运行的动效代码。

- **一个入口**：根目录的 `SKILL.md` 是唯一注册项，其余内容按任务按需读取。
- **17 个现成效果**：鱼群、地球、K 线、克拉尼图形、微信聊天等，附完整源码。
- **完整制作流程**：产品讲解片、品牌发布片、HyperFrames、Remotion、音效与质检。
- **可直接复制的工程**：19 个上游仓库与 3 个外部渲染工程。

内容整合自 [vibe-motion](https://github.com/vibe-motion) 的公开仓库、外部渲染工程与本地制作流程，每个工程都保留原有来源、commit 与许可信息，记录在 [`catalog/repos.json`](catalog/repos.json)。维护者：[LiuYihey](https://github.com/LiuYihey)。

## 快速开始

### 1. 安装

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

Agent 通常在启动时扫描技能目录。安装完成后重启 Agent 或新开会话，确认技能列表中出现 `vibe-motion`。

### 2. 描述你想要的结果

```text
使用 $vibe-motion，把这张 PNG Logo 做成可编辑的 SVG 揭示动画，
交付 HTML、MP4 和关键帧质检图。
```

```text
使用 $vibe-motion，基于 wechat-2d 制作微信聊天动画。
先把工程复制到当前工作区，再修改消息、尺寸和时长。
```

Agent 会从根 `SKILL.md` 判断任务类型，读取对应分支的 `GUIDE.md`，再据此完成实现、渲染和检查。

## 覆盖范围

| 类别 | 内容 |
| --- | --- |
| 渲染效果（17 个） | 克拉尼图形、上色、打字机、鱼眼、聚光灯、透视错觉、Pixel2Motion、线帘、程序鱼、3D 照片墙、K 线、黑胶、尺子进度、地球、微信聊天、动画原则、品牌发布片 |
| 产品视频 | 三种讲解片（平静演示、高能宣传、一镜到底产品旅程）、视频制作编排、Motion B-roll、SAM 2 抠像 |
| 代码动效 | HyperFrames、GSAP、Remotion 最佳实践，2D / 3D 脚手架 |
| 音频 | 音效检索、CC0 音效库、节拍匹配、混音与响度质检 |
| 工程源码 | 19 个 vibe-motion 组织仓库（含 3 个鱼群分支、2 个 Code Motion Explainer 分支）、3 个外部渲染工程 |

官方 Release 中的大体积安装包和未公开付费音效没有重复提交，获取方式见[项目目录](catalog/projects.md)。

## 使用

### 检索与查看

不确定该用哪个分支时，可以直接查：

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
```

`find` 检索分支说明与项目文档，`info` 显示对应工程的来源与版本信息。

### 复制工程到工作区

```bash
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

`copy` 会把整个工程复制到指定目录，并补上 auto-motion、Remotion starter 等工程运行时需要的 `SKILL.md`。这些文件只写入你的工作区，不会进入全局技能目录。

完整的项目清单与启动方式见[项目目录](catalog/projects.md)。

## 目录结构

```text
vibe-motion/
├── SKILL.md                 # 唯一注册入口：判断任务并路由到分支
├── branches/
│   ├── official/            # 17 个原始效果分支 + 官方音效
│   ├── local/               # 视频制作、讲解片、HyperFrames、音效、质检
│   └── sound/               # 个人演进版音效工作流
├── projects/
│   ├── org/                 # 19 个上游仓库与完整作品
│   └── renderers/           # Chladni、微信 2D、尺子进度外部工程
├── scripts/vm.py            # 检索、复制、体检、重建索引
└── catalog/                 # 分支树、项目导航、上游版本
```

- [`catalog/skills.json`](catalog/skills.json)：分支树与注册入口的结构化索引。
- [`catalog/projects.md`](catalog/projects.md)：全部工程的导航与启动说明。
- [`catalog/repos.json`](catalog/repos.json)：上游仓库、分支、commit 与许可来源。

`branches/` 与 `projects/` 下的内容都是按需阅读的文档和源码，不要单独复制到技能根目录，也不要把它们注册成独立技能。

## 升级

如果此前安装过旧版多入口布局，`git pull` 只会更新仓库，已经复制到技能目录里的旧副本不会自动消失，Agent 仍会看到大量独立入口。升级时执行一次清理：

```bash
# 1. 更新仓库
git -C ~/.agents/skills/vibe-motion pull --ff-only

# 2. 预览将被清理的旧目录
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills

# 3. 确认后执行：旧目录移动到 ~/.agents/skill-backups/，不会被删除
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills --apply
```

- 若旧版专项曾被本地修改，默认不会被移动；确认不再需要时加 `--include-modified` 一并备份。
- 技能目录是 `~/.claude/skills`、`~/.codex/skills` 等其他路径时，对每个路径各执行一次，也可先用以下命令检查：

```bash
python ~/.agents/skills/vibe-motion/scripts/vm.py doctor --skills-root ~/.agents/skills
```

- 用复制方式而非 Git 安装时，先删除整个旧 `vibe-motion` 目录再复制新版，否则旧的 `*/SKILL.md` 会残留。

清理后重启 Agent，技能列表中应只剩 `vibe-motion` 一个入口。

## 维护

更新上游源码后，修改 [`catalog/repos.json`](catalog/repos.json) 中的版本信息，再重建索引：

```bash
python scripts/vm.py catalog
```

该命令只更新 `catalog/` 下的索引，不联网，也不改动源码。

## 许可

这是多来源集合，不存在覆盖全部内容的单一许可证。各工程的 LICENSE、第三方声明以及字体、音乐、模型、角色和商标条款继续生效，分发或商用前请查看对应目录的 `LICENSE`、`THIRD_PARTY_NOTICES`、`LICENSES`。

`branches/local/` 是本地制作流程的整合，不代表 Vibe Motion 官方内容。
