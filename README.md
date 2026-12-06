<p align="right">
  简体中文 | <a href="./README.en.md">English</a>
</p>

# Vibe Motion Collection

一个供 AI Agent 使用的完整代码动效集合：一个 `vibe-motion` 总入口，加上可独立使用的专项 Skills、完整 Remotion / Three.js 工程、自动视频工作流、音效库与制作质检工具。

本仓库由 [LiuYihey](https://github.com/LiuYihey) 维护，基于 [vibe-motion](https://github.com/vibe-motion) 的公开内容整合，并保留各项目的来源、提交记录与许可证。它不是把所有说明塞进一个上下文，而是让 Agent 先总览任务，再按需读取对应子包。

## 安装到所有 Agent

将仓库放到各 Agent 共用的全局技能目录：

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

如果目录已经存在：

```powershell
git -C "$HOME\.agents\skills\vibe-motion" pull --ff-only
```

Claude Code、Codex、TRAE 等会读取 `~/.agents/skills` 的 Agent 可直接发现 `vibe-motion`。原来的 17 个专项 Skill 仍位于仓库根目录；需要继续以独立名称调用时，可将这些子目录也安装到各自的技能目录。

也可以使用技能安装器选择单独的 Skill：

```bash
npx skills add LiuYihey/vibe-motion
```

集合包含大量预览视频、贴图、模型与完整工程，体积明显大于普通 Skill 包。只需要轻量指令时，仍可单独安装根目录中的某个效果 Skill。

## 使用方式

直接描述任务并指定总入口：

```text
使用 $vibe-motion，把这张 PNG Logo 做成可编辑的 SVG 揭示动画，
交付 HTML、MP4 和关键帧质检图。
```

```text
使用 $vibe-motion，基于 projects/renderers/wechat-2d 制作一段微信聊天动画。
先把工程复制到当前工作区，再修改消息、尺寸和时长。
```

```text
使用 $vibe-motion，为这条产品演示完成音效选择、节拍对齐和混音，
并从最终 MP4 测量响度与 true peak。
```

Agent 会读取根目录 [SKILL.md](SKILL.md)，再进入相应专项说明。也可以手动检索：

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
```

复制完整工程到可写工作区：

```bash
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

不要直接在全局共享目录里安装依赖、修改场景或输出成片。复制到项目工作区后再编辑和渲染。

## 集合里有什么

| 分区 | 内容 |
| --- | --- |
| 根目录 17 个 Skill | 克拉尼粒子、上色转场、打字机动画、鱼眼聚焦、聚光灯、透视错觉、Logo 动效、线帘、程序鱼、3D 照片墙、K 线、黑胶、尺子进度、地球航线、微信聊天、迪士尼动画原则、品牌发布片 |
| `projects/org/` | 组织全部 19 个公开仓库的源码或默认分支快照，包括 auto-motion、两种脚手架、code-motion-explainer、Remotion starter、hoverslam、鱼群变体、浏览器扩展和官网 |
| `projects/renderers/` | 三个 Skill 直接依赖的外部渲染工程：3D-Chladni、wechat-2d、ruler-progress-animator |
| `sound/` | 个人 `sound-skill` Fork 与本机演进版使用说明，包含 Freesound 搜索、下载脚本 |
| `extensions/official/sound/` | Vibe Motion 官方 sound Skill 原始快照 |
| `extensions/local/` | 视频制作编排、CC0 音效库与混音、Motion B-roll、SAM 2 主体分离、三种产品讲解片、HyperFrames、GSAP、Remotion 最佳实践，以及可选的 Mobius 审美规则 |
| `catalog/` | 全部 Skill 索引、项目导航、上游仓库与精确 commit 清单 |

完整目录和启动方式见 [项目目录](catalog/projects.md)；机器可读清单见 [repos.json](catalog/repos.json) 与 [skills.json](catalog/skills.json)。`repos.json` 同时记录本地兼容修改、重复来源和未纳入 Git 的内容。

## 典型任务入口

| 想做什么 | 优先读取 |
| --- | --- |
| 产品宣传片、App 功能演示、社交视频 | `extensions/local/video-production/SKILL.md` |
| 官网或品牌素材驱动的发布片 | `brand-launch-video-star/SKILL.md` |
| 脚本、SRT、技术原理或 UI 流程的可编辑代码动画 | `projects/org/remotion-code-motion-explainer/SKILL.md` |
| 已有 SRT，希望自动拆镜头并连续生成 | `projects/org/auto-motion/PROMPT.md` |
| HTML / HyperFrames 视频、字幕、旁白、转场 | `extensions/local/hyperframes/SKILL.md` |
| Logo 矢量化与动效 | `pixel2motion/SKILL.md` |
| 动画僵硬、不自然、缺少节奏感 | `disney-animation-rule-skill/SKILL.md` |
| 真人口播配动态图形 B-roll | `extensions/local/motion-broll/SKILL.md` |
| 音效搜索、混音、响度验证 | `sound/SKILL.md` 与 `extensions/local/sound-effects/SKILL.md` |
| 三维粒子、地球、鱼群、软体物理 | `3d-chladni-render/`、`threejs-earth-render/`、`projects/org/threejs-boids-aquarium/`、`projects/org/hoverslam/` |

## 完整快照与更新

本仓库采用**源码快照**而非 Git Submodule。克隆主仓库即可获得全部已收录文件，不需要先初始化子模块。以下内容不进入 Git：

- `node_modules`、Python 虚拟环境、浏览器和模型缓存；
- 渲染帧、临时视频、测试输出；
- `.env`、密钥与本机凭据；
- 下载后生成的依赖或构建垃圾。

上游 Release 中的桌面安装包、屏保和付费音效不重复提交。[项目目录](catalog/projects.md) 提供官方下载位置与未公开内容的明确说明。

更新上游快照后，应同步修改 `catalog/repos.json` 中的分支和 commit，并运行：

```bash
python scripts/vm.py catalog
```

该命令只重新扫描 `SKILL.md`，不会联网或替换源码。

## 许可证与署名

这是一个多来源集合，**不存在覆盖所有子项目的单一许可证**。每个目录继续适用其原有 LICENSE、README、第三方声明和素材条款：

- 代码、模板和脚本按各自项目的许可证使用；
- 演示图片、音乐、字体、角色、模型与商标可能有单独限制；
- CC BY、CC BY-SA、CC BY-NC 等要求必须按原条目保留署名、相同方式共享或非商业限制；
- `extensions/local/` 是本机相关工作流的整合，不应标称为 Vibe Motion 官方内容；
- `extensions/local/mobius-promo-taste/` 是可选的产品专用偏好，与通用任务无关时无需读取。

公开上游项目的原始地址均可在 [repos.json](catalog/repos.json) 中追溯。若某个项目缺少许可证，不代表可以任意再分发或用于商业用途。
