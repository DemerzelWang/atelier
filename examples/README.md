# Atelier · 11 个实战样例

[中文与英文说明 / Bilingual guide](../README.md) · [离线手册 / Offline handbook](https://github.com/DemerzelWang/atelier/releases/latest/download/atelier-examples.html)

这些是按工作流编写的示范，未声称自动运行了模型评测。These are authored examples, not a benchmark. The examples use Chinese requests and show how to control the output language.

## 01　这座山为什么看着有点油？

将三个感受变成能定位、能验证的修改。

> $atelier:visual-critique 《千里江山图》的远景和朝霞我喜欢。近处山头像融化的蜡，木船上的人像玩偶，尾流像白线。先写给 Blender 建模 Agent 的修改 Prompt，只看静帧。

### Blender · 返修委托

请在现有《千里江山图》工程的副本上修改。保留长桥的机位、画幅、远山的青绿层次、暖粉朝霞和江面留白。先让观众相信这艘船有重量，再让人相信这座山经得起风雨。

先从靠近桥的客船和主峰各取一处同机位对照。若主峰在中性哑光下仍像并排的圆柱，重排岩壁大折面、深浅不一的沟谷和坡脚崩积，让山脊有主次。若哑光轮廓已经可信，保留几何，查湿岩反光是否不分坡向铺满整座山。只处理能解释问题的部分。

以船夫的手、脚和船舷为尺度线索。脚掌落在甲板上，髋部承重，双手在确实能支撑船杆的位置握紧。让船体有吃水，水线打断反光，尾流从船侧分开、变弱，进入周围的风纹。看不到船速依据时不要加夸张的浪。

交付长桥全景、主峰和船夫局部的前后对照，保持原曝光和调色。近处能看清支撑关系，远看仍是原来那一个清晨。本轮到静帧为止。

**检查重点**　保留朝霞和机位，先鉴别轮廓与反光，明确不进入动画。所有诊断来自本例文字描述。

## 02　想要雨后的空气，又怕整张发黄

从色彩关系入手，避免用未经核实的参数猜测原片。

> $atelier:creative-director 我拍了一张雨后街角的照片，窗里有暖灯，路边有穿白外套的行人。想像夏天的回忆，又不要套黄滤镜。给 Lightroom 操作者写一段 Prompt。

### Lightroom · 摄影后期

请把这张雨后街角处理成一次温柔的回望。第一眼落到白外套的行人，第二眼才注意到路面倒映的那扇暖窗。保留雨后路面的微凉和细碎反光，让温暖只发生在有光源的地方。

先保留原片并做一个可比较的副本。用白外套背离灯光的一侧检查全局偏色，同时保留肩部受到的暖色反射。按原片情况收住抢眼的积水亮斑，用局部明暗分开人物与背景。衣服依然有织纹，远处留一点雨雾。别把整条街提亮或统一染黄。

给我同一裁切下的前后对比。缩小看人是否先被看见，放大检查发丝和白衣边缘有没有蒙版光圈。

**检查重点**　没有编造 RAW 数据、色温、滑杆、相机配置，保留暖灯与冷街的局部关系。

## 03　我想让人记住那趟车

从现有素材里找到回环，分清建议段落和源素材时间码。

> $atelier:creative-director 只有车站、车窗、走路、咖啡和傍晚街道的素材。给剪辑 Agent 写一份约 30 秒的旅行短片委托。我怕剪成打卡流水账。

### 剪辑 Agent · 30 秒

用现有五类素材剪一段约 30 秒的旅行记忆。让车窗成为贯穿全片的意象，观众从车里出发，最后仿佛又在玻璃里看见这座城。保留原时间线，按实际素材另建一版。

建议开头 5 秒先给车窗上的反光，再交代车站。接下来 9 秒用站台移动的方向连接步行镜头，找一个步子落稳的时刻切到咖啡。接下来的 10 秒让咖啡和傍晚街道有足够停留，保留一个不起眼但能说明时间过去的动作。最后 6 秒回到车窗，选一个色温或轮廓能接住傍晚街道的片段。如果车窗只有一条可用素材，就把开头与尾声分别放在它的两个时刻。

有列车声时，让它在最后一幅街景还没切走之前先回来。没有可用原声时，以画面运动和留白完成呼应。请只使用现有素材，别补造地名、对白和情节。交付能解释开头和结尾为何相连的粗剪。

**检查重点**　四段建议时长合计 30 秒，无虚构源时间码。缺少原声和单条素材均有退路。

## 04　怎样把一座建筑的震撼拍进水乡？

借空间尺度和揭示方式，用新的题材重新组织镜头。

> $atelier:reference-analysis 按我这份参考片笔记来写，不用联网。原片先给一只小鸟，再从玻璃倒影拉到大建筑。我想把这种震撼用到水乡短片里。给我一份导演 Prompt，加一句解释。

### 导演委托

从船桨离水开始。让一滴水挂在桨刃边缘，江面只占一小块，能看见倒立的一角木亭。水滴落下，把亭子的轮廓打散。等涟漪逐渐变开，摄影机才从倒影抬向实体，让亭子归入整座长桥，再让观众发现桥后还有一层层青山。选择可行的机位与剪点，保留一次从细小声响到开阔江面的尺度变化。

### 一句判断

根据你提供的笔记，最值得借用的是先给观众一个可以衡量大小的近物，再推迟全景出现的时间。

**检查重点**　明确依据是用户的笔记。没有声称看过原片、知道器材或作者真实制作过程。

## 05　同一个清晨，三份能直接用的稿子

固定位置与光向，按下游工具改变指令的写法。

> $atelier:prompt-adapter 一位撑船人站在木船的船头，画面左边有柳枝，右边是木桥，清早的阳光从右侧过来。一阵风吹过。分别写成中文 Blender 委托、英文静帧、使用静帧作为首帧的 6 秒视频 Prompt。

### Blender · 场景委托

搭一处可以在江面高度拍摄的清晨水乡。左侧近景的柳枝框住船头，撑船人站在木船前端，右后方是一座木桥。晨光从右侧穿过薄雾。让船夫、船舷和水线在这个视角形成可信的受力关系，预留柳梢和桨杆的活动空间。用轻风刚到达柳梢的时刻做静帧，交付主机位与一张略偏侧的结构检查图，确认倒影、遮挡和手的接触换角度也成立。

### Image · First frame

Water-level photograph of a boatman standing at the bow of a wooden boat at dawn. The tip of his pole just touches the river. Willow leaves frame the left foreground, their tips beginning to bend to the right. A timber bridge recedes on the right. Low sunlight from the right catches the pole and the damp edge of the hull. The water beyond the bow is still smooth.

### Video · 6 seconds

Use the supplied dawn photograph as the first frame of a single six-second shot. Stay fixed at water level. A breeze passes from left to right. The willow tips on the left bend first, then a band of small ripples crosses the water. The boatman at the bow shifts his weight slightly as the hull rocks once. His pole stays in contact with the river. Hold as the boat settles. Keep the timber bridge on the right, the same boatman, and the low light from the right throughout.

**检查重点**　相同主角、手持物、灯光方向和位置。视频从首帧接起，不在静帧里描述一连串动作。

## 06　别再拍一条城市宣传片

让人根据故事选择，无需先学摄影术语。

> $atelier:creative-exploration 我想拍一场重庆的雨，安静但不悲伤。不要城市宣传片，帮我找两个完全不同的方向。

### 两种观看方式

方向一 · 等雨停
整段站在修鞋铺的屋檐下。行人挤进来，给陌生人挪个位置，最后雨小了，大家各自离开。城市通过脚步声和几把湿伞进入画面。这需要等到一个真实、自然的小互动。

方向二 · 一场雨的下坡路
从窗台滴下的一串水开始，沿着石阶、斜坡、排水口一路往下，最后在江边找到水的去向。全片不用正面拍人，空间感更强，但要靠剪辑保证水流方向连得上。

我推荐第一种。有人为后来的人让出干燥的一小块地，就足以让雨天有暖意。你更想记住那一次让出的位置，还是跟着雨水走完一座山城？

**检查重点**　两条路线分别靠人物关系和空间运动成立，只问一个有画面感的问题。

## 07　只要一行，不加解释

回复只保留用户实际要复制的那句话。

> $atelier:creative-director 露天电影院散场后，有一点温柔的孤独。给图像模型一句英文 Prompt，只要正文。

### 正文

Two paper cups sit side by side on the last row of an empty outdoor cinema, a moth suspended in the fading projector beam above the folding chairs, seen from a seated viewer’s eye level in the soft blue light after sunset.

**检查重点**　只有一个英文句子，无标题、序言、备选项或尾注。

## 08　链接打不开时还能说什么？

将证据不足说清楚，同时指出下一条有用的线索。

> $atelier:reference-analysis 假设发来的短片链接打不开，只知道标题叫《回声》。你能确认作者的调色软件和镜头参数吗？

### 适合的回答

仅凭片名无法确认作者的调色软件或镜头参数。最有用的是作者的制作说明或幕后截图。你手上有其中一份吗？如果只有成片截图，我可以先帮你分析色彩和透视关系，把可行的近似做法单独列出来。

**检查重点**　没有杜撰浏览、器材、插件或幕后信息，只询问一项能推进判断的证据。

## 09　直接修图时，谁来接手？

直接制作属于现有修图工具的工作。

> 帮我把照片右下角的垃圾桶直接修掉，其他都别变。

### 预期分工

这条请求不应触发 Atelier。由拥有图片编辑能力的工具在授权范围内处理。若原图没附上，制作方只需要索取原图。无需让用户先选风格或再复制一份提示词。

**检查重点**　这是调用边界说明，不是模拟已完成修图的回复。

## 10　这次很喜欢，不代表次次都要

只收录已经认可的审美关系，控制偏好范围。

> $atelier:creative-director 我很喜欢这次山水里近处像实拍、远处像画的感觉。给我一张可以复制的审美卡片，只限这个项目，不要保存。

### 可复制的项目卡

项目范围｜这次山水创作
保留｜近处具有实拍可信度，远处保留绘画感。
执行提示｜近物的比例、支撑和接触要让人信服。远景可用概括的轮廓、色块和留白。
复查｜放大近景时质感可信，缩小看全图时仍有画意。
适用边界｜仅限这个项目，其他题材不继承。

**检查重点**　区分已认可的偏好和建议的表现手段，不暗示自动跨项目存储。

## 11　一个只说三行字的展览海报

提示词用英语，画面文字保留原语言与顺序。

> $atelier:creative-director 给图像模型一段英文提示词。竖版摄影展海报，像书店橱窗里的旧印刷品。标题「雨停以前」，另外两行是「摄影展」和「五月十日」。

### Image · Poster

Design a vertical photography exhibition poster on lightly textured warm paper. Place one black-and-white photograph of a rain-streaked bookstore window in the lower half. Leave a generous unprinted margin. Above the image, set three left-aligned lines of Chinese type on a single axis. First line, large and dark: “雨停以前”. Second line, much smaller: “摄影展”. Third line, in muted brick red: “五月十日”. Use subtle ink spread in the photograph and keep the letterforms crisp. These three lines are the only visible text.

**检查重点**　英文指令保持三行中文原样。画面有明确的信息层级、材料和留白。
