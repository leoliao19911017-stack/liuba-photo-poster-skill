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

## Pinterest 选图实测

先在 Pinterest 挑选照片，核实公有领域授权后下载官方原片，再用本技能逐张编辑。点击原片和海报可查看大图。

### 工位人像 · RELAY

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/pinterest-tests/portrait-original.jpg" width="320" alt="1941 年，电子技术员在工位上作业的彩色照片">](docs/images/pinterest-tests/portrait-original.jpg) | [<img src="docs/images/pinterest-tests/portrait-poster.jpg" width="320" alt="RELAY 复古彩印海报，技术员与大字叠印">](docs/images/pinterest-tests/portrait-poster.jpg) |

[Pinterest 对应照片](https://i.pinimg.com/236x/ff/4a/17/ff4a176d6e379f2c0c0d10d7907813ee.jpg) · [美国国会图书馆原片](https://www.loc.gov/item/2017878368/)

### 古典吉他 · TONE

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/pinterest-tests/object-original.jpg" width="320" alt="大都会艺术博物馆收藏的 Stauffer 吉他原片">](docs/images/pinterest-tests/object-original.jpg) | [<img src="docs/images/pinterest-tests/object-poster.jpg" width="320" alt="TONE 复古彩印海报，吉他琴颈越过木色衬线大字">](docs/images/pinterest-tests/object-poster.jpg) |

[Pinterest 对应照片](https://i.pinimg.com/236x/8a/80/c8/8a80c8f745ca9c95421fa2132cd39a19.jpg) · [大都会艺术博物馆原片](https://www.metmuseum.org/art/collection/search/503928)

### 约书亚树夜景 · VIGIL

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/pinterest-tests/tree-original.jpg" width="320" alt="约书亚树国家公园夜景原片，树边有一顶发光的帐篷">](docs/images/pinterest-tests/tree-original.jpg) | [<img src="docs/images/pinterest-tests/tree-poster.png" width="320" alt="VIGIL 复古彩印海报，约书亚树枝穿过深青色衬线大字">](docs/images/pinterest-tests/tree-poster.png) |

[Pinterest 对应照片](https://i.pinimg.com/236x/a3/89/7e/a3897e2ad31afba20e3933edbfc058fe.jpg) · [美国国家公园管理局原片](https://npgallery.nps.gov/AssetDetail/a2a8fca1-f81e-4e60-80e1-ced3bb9afeaf)

[选图入口、原片权利与生成记录](docs/photo-sources.md#pinterest-选图实测)

## 此前的样片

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
