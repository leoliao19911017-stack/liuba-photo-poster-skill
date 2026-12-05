# Liuba Photo Poster Skill

把一张照片做成 3:4 竖版复古彩印海报。上方是暖米白纸和两行英文短诗，中间是从原片取色的巨幅衬线单词。树梢、帽檐或瓶口沿原有轮廓穿过字面，照片与标题都带有细密的彩色圆形网点。

## 原始测试样图

| DUSK | GATE | HUSH |
| --- | --- | --- |
| [![DUSK，暮色里的树梢穿过蓝色大字](docs/images/user-tests/dusk.png)](docs/images/user-tests/dusk.png) | [![GATE，收费站拱顶穿过赭色大字](docs/images/user-tests/gate.png)](docs/images/user-tests/gate.png) | [![HUSH，路灯穿过夕阳色大字](docs/images/user-tests/hush.png)](docs/images/user-tests/hush.png) |

| ASCENT | EMBER |
| --- | --- |
| [<img src="docs/images/user-tests/ascent.png" width="285" alt="ASCENT，斜向高架桥遮住蓝绿色大字">](docs/images/user-tests/ascent.png) | [<img src="docs/images/user-tests/ember.png" width="285" alt="EMBER，枯枝与铜红色大字相叠">](docs/images/user-tests/ember.png) |

这五张是作者提供的早期测试，保留了右上角的 `ORIGINAL` 小图。当前版直接交付独立海报，前后对比可以放在海报外展示。

## 人物与物体实测

在 Pinterest 找到对应图像，再向原发布机构核实原片与授权。点击任一图片可查看大图。

### 月面人物 · DUST

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/tests/person-original.jpg" width="320" alt="NASA 原片，巴兹·奥尔德林站在月面上">](docs/images/tests/person-original.jpg) | [<img src="docs/images/tests/person-poster.jpg" width="320" alt="DUST 复古彩印海报，宇航服头盔和肩部穿过衬线大字">](docs/images/tests/person-poster.jpg) |

### 人像 · RISE

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/tests/portrait-original.jpg" width="320" alt="NASA 原片，珍妮特·埃普斯穿着宇航服站在舱门内">](docs/images/tests/portrait-original.jpg) | [<img src="docs/images/tests/portrait-poster.jpg" width="320" alt="RISE 复古彩印海报，人物穿过红色大字进入暖米白留白">](docs/images/tests/portrait-poster.jpg) |

### 静物 · GLEAM

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/tests/object-original.jpg" width="320" alt="物体测试原片，路易斯·康福特·蒂芙尼的玻璃花瓶">](docs/images/tests/object-original.jpg) | [<img src="docs/images/tests/object-poster.jpg" width="320" alt="GLEAM 复古印刷海报，玻璃花瓶与衬线大字叠印">](docs/images/tests/object-poster.jpg) |

[照片来源、权利状态与实测记录](docs/photo-sources.md)

## 使用

将仓库下载或克隆到 Codex 用户技能目录，并保留 `liuba-photo-poster-skill` 文件夹名。目录通常是 `~/.codex/skills/`。上传一张照片，在支持参考图编辑的会话中输入：

```text
用 $liuba-photo-poster-skill 把这张照片做成一张 3:4 竖版复古印刷海报。
```

也可以指定大字、两行英文短诗，或指出哪些人物、道具和场景细节需要保留。工作流程见 [SKILL.md](SKILL.md)，逐图填写的提示词和局部修正方法见 [编辑模板](references/edit-prompt.md)。
