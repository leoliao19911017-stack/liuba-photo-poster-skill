# Liuba Photo Poster Skill

## 海报风格

- **复古印刷（默认）** · 米白纸、两行短诗、衬线大字和彩色半色调。上传照片后说「用 $liuba-photo-poster-skill 做一张复古印刷海报」。
- **第二世界** · 上半保留等比裁切后的原片，下半把照片里的形状变成一个可见的动作。上传照片后说「用 $liuba-photo-poster-skill，风格选第二世界」。使用 ImageGen 创作纸面，合成需要 Python 3 和 FFmpeg（含 ffprobe）。[查看第二世界流程](references/second-world.md)
- **艺术明信片** · 原片、细纤维撕边、丝网印刷小插画和一枚圆邮戳。上传照片后说「用 $liuba-photo-poster-skill，风格选明信片」。[查看艺术明信片流程](references/postcard.md)

## 第二世界

海报上半保留原片，下半把照片里的一处形状变成纸面上的动作。

### 水纹 · 卷起一条弧线

| 原片 | 第二世界海报 |
| --- | --- |
| [<img src="docs/images/second-world/water-ripples-original.jpg" width="280" alt="原片：水坑里两道深色水纹绕过浅色石子">](docs/images/second-world/water-ripples-original.jpg) | [<img src="docs/images/second-world/water-ripples-second-world.png" width="280" alt="成品：一名黑线小人把其中一道水纹卷成一卷">](docs/images/second-world/water-ripples-second-world.png) |

两道水纹落到象牙纸上，其中一道被卷了起来。[原片：Unsinsis12，Wikimedia Commons，CC0](https://commons.wikimedia.org/wiki/File:Water_Rippling_In_Puddle.jpg)

### 自行车 · 穿过车架的捷径

| 原片 | 第二世界海报 |
| --- | --- |
| [<img src="docs/images/second-world/bicycle-original.webp" width="280" alt="模拟原片：灰砖路边停着一辆深绿色自行车">](docs/images/second-world/bicycle-original.webp) | [<img src="docs/images/second-world/bicycle-second-world.png" width="280" alt="成品：一名黑线小人扶着车架弯管，沿它搭成的桥跨过纸缝">](docs/images/second-world/bicycle-second-world.png) |

自行车的两根车架管搭成一座小桥，一个人从上面跨过纸缝。[原片：《停靠》的模拟街景](docs/gallery-zh.md)

## 艺术明信片

原片保留完整取景。撕边以下用象牙纸、低饱和的丝网印刷小画和地点日期字段排版。

| 原片 | 艺术明信片 |
| --- | --- |
| [<img src="docs/images/second-world/bicycle-original.webp" width="280" alt="模拟原片：灰砖路边停着一辆深绿色自行车">](docs/images/second-world/bicycle-original.webp) | [<img src="docs/images/postcard/bicycle-postcard.png" width="280" alt="明信片：保留自行车原片，撕边下方是一辆丝网印刷质感的小自行车">](docs/images/postcard/bicycle-postcard.png) |

[原片：《停靠》的模拟街景](docs/gallery-zh.md)

[中文版海报](docs/gallery-zh.md)

## 风景

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/pinterest-tests/tree-original.jpg" width="310" alt="约书亚树与营地夜景，原片">](docs/images/pinterest-tests/tree-original.jpg) | [<img src="docs/images/pinterest-tests/tree-poster.png" width="310" alt="约书亚树与营地夜景，生成海报 VIGIL">](docs/images/pinterest-tests/tree-poster.png) |
| [<img src="docs/images/gallery/landscapes/badlands-original.jpg" width="310" alt="恶地国家公园红色岩脊，原片">](docs/images/gallery/landscapes/badlands-original.jpg) | [<img src="docs/images/gallery/landscapes/badlands-poster.png" width="310" alt="恶地国家公园红色岩脊，生成海报 SEAM">](docs/images/gallery/landscapes/badlands-poster.png) |
| [<img src="docs/images/gallery/landscapes/patagonia-original.jpg" width="310" alt="南巴塔哥尼亚冰原，原片">](docs/images/gallery/landscapes/patagonia-original.jpg) | [<img src="docs/images/gallery/landscapes/patagonia-poster.png" width="310" alt="南巴塔哥尼亚冰原，生成海报 THAW">](docs/images/gallery/landscapes/patagonia-poster.png) |
| [<img src="docs/images/gallery/landscapes/stanton-original.jpg" width="310" alt="斯坦顿山与麦克唐纳湖倒影，原片">](docs/images/gallery/landscapes/stanton-original.jpg) | [<img src="docs/images/gallery/landscapes/stanton-poster.png" width="310" alt="斯坦顿山与麦克唐纳湖倒影，生成海报 ECHO">](docs/images/gallery/landscapes/stanton-poster.png) |
| [<img src="docs/images/gallery/landscapes/old-faithful-original.jpg" width="310" alt="黄石老忠实间歇泉，原片">](docs/images/gallery/landscapes/old-faithful-original.jpg) | [<img src="docs/images/gallery/landscapes/old-faithful-poster.png" width="310" alt="黄石老忠实间歇泉，生成海报 PLUME">](docs/images/gallery/landscapes/old-faithful-poster.png) |

## 人物

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/pinterest-tests/portrait-original.jpg" width="310" alt="电子技术员在工位作业，原片">](docs/images/pinterest-tests/portrait-original.jpg) | [<img src="docs/images/pinterest-tests/portrait-poster.jpg" width="310" alt="电子技术员在工位作业，生成海报 RELAY">](docs/images/pinterest-tests/portrait-poster.jpg) |
| [<img src="docs/images/tests/person-original.jpg" width="310" alt="巴兹·奥尔德林站在月面，原片">](docs/images/tests/person-original.jpg) | [<img src="docs/images/tests/person-poster.jpg" width="310" alt="巴兹·奥尔德林站在月面，生成海报 DUST">](docs/images/tests/person-poster.jpg) |
| [<img src="docs/images/tests/portrait-original.jpg" width="310" alt="珍妮特·埃普斯站在舱门内，原片">](docs/images/tests/portrait-original.jpg) | [<img src="docs/images/tests/portrait-poster.jpg" width="310" alt="珍妮特·埃普斯站在舱门内，生成海报 RISE">](docs/images/tests/portrait-poster.jpg) |
| [<img src="docs/images/gallery/people/migrant-mother-original.jpg" width="310" alt="多萝西娅·兰格的《移民母亲》，原片">](docs/images/gallery/people/migrant-mother-original.jpg) | [<img src="docs/images/gallery/people/migrant-mother-poster.jpg" width="310" alt="多萝西娅·兰格的《移民母亲》，生成海报 HOLD">](docs/images/gallery/people/migrant-mother-poster.jpg) |
| [<img src="docs/images/gallery/people/curveball-original.jpg" width="310" alt="沃尔特·约翰逊示范曲球握法，原片">](docs/images/gallery/people/curveball-original.jpg) | [<img src="docs/images/gallery/people/curveball-poster.jpg" width="310" alt="沃尔特·约翰逊示范曲球握法，生成海报 CURVE">](docs/images/gallery/people/curveball-poster.jpg) |

## 室内

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/gallery/interiors/reading-room-original.jpg" width="310" alt="美国国会图书馆阅览室，原片">](docs/images/gallery/interiors/reading-room-original.jpg) | [<img src="docs/images/gallery/interiors/reading-room-poster.jpg" width="310" alt="美国国会图书馆阅览室，生成海报 READ">](docs/images/gallery/interiors/reading-room-poster.jpg) |
| [<img src="docs/images/gallery/interiors/moore-parlor-original.jpg" width="310" alt="威廉·穆尔宅邸会客厅，原片">](docs/images/gallery/interiors/moore-parlor-original.jpg) | [<img src="docs/images/gallery/interiors/moore-parlor-poster.jpg" width="310" alt="威廉·穆尔宅邸会客厅，生成海报 CHECK">](docs/images/gallery/interiors/moore-parlor-poster.jpg) |
| [<img src="docs/images/gallery/interiors/saturn-workshop-original.jpg" width="310" alt="土星一号装配车间，原片">](docs/images/gallery/interiors/saturn-workshop-original.jpg) | [<img src="docs/images/gallery/interiors/saturn-workshop-poster.jpg" width="310" alt="土星一号装配车间，生成海报 SPAN">](docs/images/gallery/interiors/saturn-workshop-poster.jpg) |
| [<img src="docs/images/gallery/interiors/yellowstone-lodge-original.jpg" width="310" alt="黄石老忠实旅馆大厅，原片">](docs/images/gallery/interiors/yellowstone-lodge-original.jpg) | [<img src="docs/images/gallery/interiors/yellowstone-lodge-poster.jpg" width="310" alt="黄石老忠实旅馆大厅，生成海报 GRAIN">](docs/images/gallery/interiors/yellowstone-lodge-poster.jpg) |
| [<img src="docs/images/gallery/interiors/french-boiserie-original.jpg" width="310" alt="法国瓦朗热维尔府邸护壁室，原片">](docs/images/gallery/interiors/french-boiserie-original.jpg) | [<img src="docs/images/gallery/interiors/french-boiserie-poster.jpg" width="310" alt="法国瓦朗热维尔府邸护壁室，生成海报 GILT">](docs/images/gallery/interiors/french-boiserie-poster.jpg) |

## 物体

| 原片 | 生成海报 |
| --- | --- |
| [<img src="docs/images/gallery/objects/teapot-original.jpg" width="310" alt="伍斯特彩绘茶壶，原片">](docs/images/gallery/objects/teapot-original.jpg) | [<img src="docs/images/gallery/objects/teapot-poster.jpg" width="310" alt="伍斯特彩绘茶壶，生成海报 STEEP">](docs/images/gallery/objects/teapot-poster.jpg) |
| [<img src="docs/images/gallery/objects/clock-original.jpg" width="310" alt="彼得·斯特雷奇的黄铜座钟，原片">](docs/images/gallery/objects/clock-original.jpg) | [<img src="docs/images/gallery/objects/clock-poster.jpg" width="310" alt="彼得·斯特雷奇的黄铜座钟，生成海报 TOLL">](docs/images/gallery/objects/clock-poster.jpg) |
| [<img src="docs/images/gallery/objects/fan-original.jpg" width="310" alt="十九世纪中国镂雕团扇，原片">](docs/images/gallery/objects/fan-original.jpg) | [<img src="docs/images/gallery/objects/fan-poster.jpg" width="310" alt="十九世纪中国镂雕团扇，生成海报 LACE">](docs/images/gallery/objects/fan-poster.jpg) |
| [<img src="docs/images/pinterest-tests/object-original.jpg" width="310" alt="斯陶弗古典吉他，原片">](docs/images/pinterest-tests/object-original.jpg) | [<img src="docs/images/pinterest-tests/object-poster.jpg" width="310" alt="斯陶弗古典吉他，生成海报 TONE">](docs/images/pinterest-tests/object-poster.jpg) |
| [<img src="docs/images/tests/object-original.jpg" width="310" alt="蒂芙尼玻璃花瓶，原片">](docs/images/tests/object-original.jpg) | [<img src="docs/images/tests/object-poster.jpg" width="310" alt="蒂芙尼玻璃花瓶，生成海报 GLEAM">](docs/images/tests/object-poster.jpg) |
