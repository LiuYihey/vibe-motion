<p align="right">
  简体中文 | <a href="./README.en.md">English</a>
</p>

# Vibe Motion Collection

一个总入口、树状分支的 AI Agent 代码动效集合。仓库根目录只有 **`SKILL.md` 一个可注册技能**；旧版 47 个注册入口已转为按需阅读的 `GUIDE.md`（另有 1 份原有的阶段参考文档，共 48 份 Guide），都不是独立 Skill。

本仓库由 [LiuYihey](https://github.com/LiuYihey) 维护，整合 [vibe-motion](https://github.com/vibe-motion) 公开内容、外部渲染工程与本地配套工作流。来源、commit、许可证和第三方素材条款均保留在各自目录与 `catalog/repos.json` 中。

## 安装

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

Agent 启动时通常会扫描技能目录。安装或升级后请重启 Agent / 新开会话，再检查技能列表。

## 从旧版升级：必须清理旧的独立副本

旧版把 17 个专项 Skill 放在根目录，并在项目中保留了多个 `SKILL.md`。如果另一台服务器曾把这些目录分别复制到技能根目录，即使 `git pull` 更新了仓库，**已经复制出去的独立目录仍会被识别**，所以会出现“1 个总入口 + 47 个独立入口”。

在运行旧安装的每台机器、每个 Agent 技能根目录执行：

```bash
# 先预览将备份哪些旧目录
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills

# 确认后执行；旧目录会移到 ~/.agents/skill-backups/，不会直接删除
# --include-modified 也会备份此前被本地更新过的旧版专项；不加则只移动哈希完全匹配的副本
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills --apply --include-modified
```

如果技能根目录是 `~/.claude/skills`、`~/.codex/skills` 或其他路径，对每个路径重复执行。也可以使用检查命令：

```bash
python ~/.agents/skills/vibe-motion/scripts/vm.py doctor --skills-root ~/.agents/skills
```

更新仓库本身：

```bash
git -C ~/.agents/skills/vibe-motion pull --ff-only
```

如果服务器采用“复制仓库内容”而不是 Git 克隆，需要先删除旧的 `vibe-motion` 目录，再复制新版；否则旧的 `*/SKILL.md` 会残留。不要把 `branches/` 或 `projects/` 里的子目录单独复制到技能根目录。

## 使用

直接调用总入口：

```text
使用 $vibe-motion，把这张 PNG Logo 做成可编辑的 SVG 揭示动画，
交付 HTML、MP4 和关键帧质检图。
```

```text
使用 $vibe-motion，基于 wechat-2d 制作微信聊天动画。
先把工程复制到当前工作区，再修改消息、尺寸和时长。
```

Agent 从根 `SKILL.md` 进入，按任务读取对应分支的 `GUIDE.md`。手动检索：

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
```

复制完整工程到可写工作区：

```bash
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

`copy` 会为 auto-motion、Remotion starter 等工程副本恢复其运行所需的项目内 `SKILL.md`。这些文件只存在于用户工作区，不会回到全局技能目录，因此不会产生额外注册。

## 目录树

```text
vibe-motion/
├── SKILL.md
├── branches/
│   ├── official/           # 17 个原始效果分支 + 官方 sound
│   ├── local/              # 视频制作、讲解片、HyperFrames、音效、QA
│   └── sound/              # 个人演进版音效工作流
├── projects/
│   ├── org/                # 19 个组织仓库、不同分支与完整作品
│   └── renderers/          # Chladni、微信 2D、尺子进度外部工程
├── scripts/vm.py
└── catalog/
```

- `catalog/skills.json`：唯一注册入口与全部分支的结构化索引。
- `catalog/projects.md`：完整项目导航和启动说明。
- `catalog/repos.json`：仓库、分支、commit、兼容修改和排除内容。
- `catalog/legacy-entries.json`：旧版 47 个入口与新 `GUIDE.md` 的对应关系。
- `catalog/project-skill-sources.json`：仅用于复制工程时恢复运行时文档。

## 覆盖范围

- **19/19 个 vibe-motion 组织公开仓库**，包括三个鱼群分支和两个 Code Motion Explainer 分支。
- **17 个原始效果 Skill**：克拉尼、上色、打字机、鱼眼、聚光灯、透视错觉、Pixel2Motion、线帘、程序鱼、3D 照片墙、K 线、黑胶、尺子、地球、微信聊天、动画原则、品牌发布片。
- **3 个外部渲染工程**和个人 `sound-skill` Fork。
- 视频制作编排、CC0 音效库与混音、Motion B-roll、SAM 2、三种产品讲解片、HyperFrames、GSAP、Remotion 最佳实践。
- 官方 Release 中的大型安装包和未公开付费音效不重复提交，下载/获取位置见 [项目目录](catalog/projects.md)。

## 更新与许可

更新上游源码后，修改 `catalog/repos.json` 的版本信息并运行：

```bash
python scripts/vm.py catalog
```

该命令只重建索引，不联网、不替换源码，也不会把 `GUIDE.md` 改成 `SKILL.md`。

这是多来源集合，不存在覆盖所有内容的单一许可证。各工程的 LICENSE、第三方声明、字体、音乐、模型、角色和商标条款继续有效。`branches/local/` 是本地工作流整合，不应标称为 Vibe Motion 官方内容。
