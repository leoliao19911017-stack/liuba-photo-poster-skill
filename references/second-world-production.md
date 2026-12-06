# 制作与复核

用少量上下文交代物理结构。下面的字段可写成一小段简报，供本次生成与修订使用。

| 字段 | 应说明什么 |
| --- | --- |
| 照片里看见的形状 | 可指出的位置、数量、变化、方向。如右侧三道平行曲线在中途同向弯折。 |
| 纸面上正在发生的事 | 谁或什么正在做一个动作，哪两处相接，动作造成什么。 |
| 纸口 | 照片与纸面可以平直相接，下半的照片切片也可以成为物件。若图形从交界线继续，写横向落点和宽度，并以裁后图为准。 |
| 文字 | 单句及其具体放置区域。顺着笔势或物件留白，控制与画幅的距离。 |

例如一条弯出的山脊能撑住折叠的纸页。先核对轮廓在原图的起伏次序，再定纸页的折角。具体轮廓有说服力时，可以只让纸页自身完成动作。多张图要重新找各自的形状，示例仅用于解释判断法。

## 固定原片

运行环境需要 Python 3 和 PATH 中的 FFmpeg、ffprobe。先检查这三个命令。脚本只处理排版、裁片与最终像素核对。ImageGen 负责图像创作。允许使用环境中已有的等价无损排版工具，但须验证同样的尺寸与像素。无法完成无损合成时，交代缺失的环节。

从技能目录运行，路径示例如下。换成用户给的照片路径和本次工作目录。支持照片的 EXIF 方向，默认宽 1200 px、成品高 1600 px。裁片为 3:2，横纵各按原比例缩放。 `--anchor-x`、`--anchor-y` 的范围为 0 到 1。它们决定溢出的边从哪侧多裁，0.5 为居中。宽度填 3 的倍数。先看 `top.png` 和 `guide.png`，必要时换锚点，用新的工作文件重新出底稿。

```text
python scripts/compose_second_world.py prepare --photo "photo.jpg" --top "top.png" --guide "guide.png" --anchor-x 0.5 --anchor-y 0.5
```

## ImageGen 编辑简报

真实传入已查看的 `guide.png`。它既是编辑对象，也是尺寸与拼接坐标参考。附件只能通过模型可用的图像输入传入。按本张图改写括号，用原照片作第二参考时写明它提供的是原物形状和材质。

```text
Edit the supplied 3:4 poster guide. Its upper 50% is locked photography.
The horizontal join stays at 50% height. All new artwork stays in the lower
50%, on warm matte natural ivory paper. Keep the finished composition flat
and front-facing, with generous negative space.

SOURCE ANCHOR: [visible structure, position, shape, direction, material].
PAPER ACTION: [one source-specific transformation, visibly underway].
PRECISION AT THE JOIN: [horizontal position/width/direction, or where the
photo cutout sits on the paper if detached]. Use that edge only where it
makes the action physically readable. Keep the rest of the join simple.
MARKS: [0–3 tiny black line figures with exact point of contact; minimal tools].
HANDWRITTEN TEXT, verbatim: "[line]" at [position], in natural black ink.
Quiet independent-magazine collage with restrained ink and realistic source
texture in the necessary cutout only. No headline, border, logo or decorative
doodles. Keep bottom artwork and words well within the panel.
```

查看生成稿实际尺寸与纸面起点。默认取整张稿的下 50%。若生成稿仍是上下双联画、实际接缝略有偏移且下区完整，可用 `--seam` 指定实测的 y/总高。若 ImageGen 给出一张独立的 3:2 纸面图，改用 `--art-mode lower`。裁切若会伤到动作或文案，就修正生成稿。若画意需要精确接续，在同一底稿上发起一次针对接缝的编辑，核对边界后再合成。

```text
python scripts/compose_second_world.py finish --top "top.png" --art "generated.png" --out "second-world.png"
python scripts/compose_second_world.py verify --top "top.png" --out "second-world.png"
```

先验原貌与比例，再验动作是否接得上、文字是否读得清。技术检查通过说明上半裁片准确进入成品。肉眼检查决定创意是否成立。若只剩散落的线条和旁观小人，回到照片里重选动作。

