# GOUWUJI HAT Rev A

采用独立躯干 IMU 的新版见 [HAT Rev B](../hat-rev-b/README.md) 与 [IMU2DXL Rev A](../imu2dxl-rev-a/README.md)。

Rev A 基于 Pollen Robotics 的 Robot HAT B1，沿用 65.0 × 30.9 mm 外形、1.0 mm 标称板厚和四层板结构。安装孔、40 针主板接头与 U11（BMI088）的装配位置沿用 B1。[B1 源设计](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/tree/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3) · [Apache-2.0](../../LICENSE)

[KiCad 9 工程](elec_RPI_Robot_HAT.kicad_pro) · [原理图](elec_RPI_Robot_HAT.kicad_sch) · [PCB](elec_RPI_Robot_HAT.kicad_pcb) · [整板 3D](../models/gowuji-hat-rev-a.stl) · [顶面彩色预览](../models/gowuji-hat-rev-a-front.png)

## 连接器与线束

| 位置 | 板端料号 | 线束端 | 信号 |
| --- | --- | --- | --- |
| J15 舵机 | CJT `A2007WV-3P`（C225336），AMP2.0，2.00 mm 单排 3 针直插 | AMP2.0 3P 线束，或 CJT `A2007H-3P` / `A2007HD-3P` 匹配线端 | 1 GND、2 `+BATT`、3 TTL DATA |
| J1 喇叭 | CJT `A1251WV-2P`（C225090），HP1.25，2 针垂直通孔 | CJT `A1251H-2P` 外壳与匹配端子 | 1 SPK+、2 SPK− |
| J2 外接麦克风 | CJT `A1251WV-2P`（C225090），HP1.25，2 针垂直通孔 | CJT `A1251H-2P` 外壳与匹配端子 | 1 GND、2 MIC+，信号与驻极体偏置共线 |

J15 取代 J3、J11、J13、J14，针序沿用 Microduck AMP2.0 HAT 的接线定义。板上方形焊盘和丝印圆点标记 1 脚。成品舵机线按 GND、`+BATT`、DATA 的实际导通关系确认极性。U8（RS‑485 收发器）为 DNP，R29 保持 U5 的对应输入为高电平，TTL 收发沿用 B1 电路。[CJT 板端插座](https://www.cjt.com/en/pd168012.html) · [Microduck AMP2.0 HAT 针序](https://github.com/kissqy/Microduck-kissqy/blob/main/hardware/AMP2.0-VERSION.md#接口针序)

J15 的 2 脚 `+BATT` 是本版原始电池电源的唯一板外接入点，同时给板上的 5 V 降压电路供电。线束要把电池正极和地分别接到 J15 的 2 脚与 1 脚，并在板外向各舵机分配电源。首次上电先断开舵机，用限流电源核对极性和 5 V 输出。整机电流和总线协议按实际舵机核对，板端负载能力以样件验证为准。

J1 沿用 PAM8406 桥接输出。两根线都接喇叭，SPK− 不接地。设计负载为 8 Ω 喇叭，A1251WV-2P 额定 1 A。[CJT A1251 外形与孔位](https://www.cjt.com/upload/A1251.pdf) · [A1251WV-2P 规格](https://jlcpcb.com/partdetail/CJT_Changjiang_Connectors-A1251WV2P/C225090)

J2 保留 B1 的外接麦克风左声道。R22 从 5 V 经 10 kΩ 给两线驻极体胶囊提供偏置。右声道插座 J9 移除，C40、R23、R37 标记为 DNP。板载 MK1 仍在原音频通路上。上游默认启用 MK1，使用外接麦克风时需在目标镜像中启用 TLV320AIC3104 的左声道 `Line1L` 采集路径。[上游音频初始化](https://github.com/pollen-robotics/microduck/blob/4024f6ee4373d38ac0a60a79157bcfb57642be9c/deploy/audio/aic3104-init.sh)

## 阻焊与印刷

KiCad 叠层记录奶油色阻焊 `#F7E6CB` 和黑色丝印，实板色泽以板厂的阻焊样板为准。构物纪标识由提供的图案转为单色矢量，已写入 `F.SilkS`。顶层保留「AMP2.0-舵机接口」「喇叭」「麦克风」中文标注。

整板彩印使用奶油色和橙色背景。实物参考图里的奶油橙在左下，石墨黄在左上，薰衣草黄在中下，天空蓝橙在右上。右下的玉绿珊瑚款沿用天空蓝款的实物轮廓，做了镜像和数字调色。[MicroDuck 官方色板](https://pollen-robotics.com/microduck/press-kit/)

彩印图稿为 65.0 × 30.9 mm 的透明 SVG，原点对齐成品板框左上角。参考图嵌在 SVG 内，背景与避让轮廓为矢量。图稿留出焊盘、孔位、元件以及构物纪标志和接口丝印。下单时将图稿和 Gerber 一并交给支持 PCB 顶面彩印的板厂，按 1∶1 对位并确认色样。[彩印 SVG](microduck-color-print.svg)

## 3D 与验证

AMP2.0 和 HP1.25 外壳模型根据 CJT 图纸制作，用于观察插入方向及空间轮廓。40 针接头和板载麦克风的 3D 几何从 B1 STEP 提取。预览使用简化的 Y1 振荡器外形。[CJT AMP2.0 图纸](https://www.cjt.com/upload/A2007.pdf) · [CJT HP1.25 图纸](https://www.cjt.com/upload/A1251.pdf)

在仓库根目录使用 `python scripts/export_hat.py --rev-a` 更新预览，需 KiCad 9（含标准 3D 模型）、CadQuery 2.8.0、Pillow 和 resvg-py 0.5.0。

KiCad 9 检查结果为 ERC 0 错误、6 条库告警，DRC 0 错误、0 未连接、0 原理图差异、3 条库告警。告警涉及上游自定义库在本地缺失及个别内嵌符号与当前标准库不同。线束配合、舵机峰值电流和音频采集尚待实物验证。
