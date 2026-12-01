# GOUWUJI BANANA Rev A（香蕉取电板）

BANANA 是独立的电池取电板：两只 4 mm 香蕉插头（BT1、BT2）插入 NP-F550 电池触点取电，经板上的自锁总电源开关 SW1 后由两个输出焊盘 P1（+BATT）、P2（GND）焊线输出。板上只有插头、开关和输出焊盘，不设连接器、电容等器件（上游的 AMP2.0 插座与输入电容已按装配方案移除）。板框 39.2 × 12.5 mm、触点间距 33.8 mm，与上游实物板一致；双层，标称板厚 1.0 mm。

[KiCad 工程](banana_power.kicad_pro) · [原理图](banana_power.kicad_sch) · [PCB](banana_power.kicad_pcb) · [整板 3D](../models/gowuji-banana-power-rev-a.stl) · [顶面预览](../models/gowuji-banana-power-rev-a.png)

正面丝印标出「电源开关」（SW1）以及电池（BT1/BT2）和输出焊盘（P1/P2）两组的极性「+」「−」。开关串在电池正极与 P1 之间，负极直连 P2。

## 接线

| 接口 | 板端焊盘 | 网络 |
| --- | --- | --- |
| 取电输出 | P1（Ø2.6 mm 圆形通孔焊盘，焊线） | +BATT（经 SW1） |
| 取电输出 | P2（Ø2.6 mm 圆形通孔焊盘，焊线） | GND |

P1/P2 焊线接 [HAT Rev B J15](../hat-rev-b/README.md#imu-与接线) 的 2 脚（+BATT）和 1 脚（GND），与 [IMU2DXL CN2](../imu2dxl-rev-a/README.md#接线与固件) 的总线针序一致。注意上游 kissqy 的 BANANA 板经 AMP2.0 线束按 HUB V3 CN1 针序（2 VIN、3 GND、1 NC）接线，与本板焊线方式不同，装配时按实板丝印及导通关系核对。SW1 按下自锁接通整机供电，额定电流按所选开关实测核验（整机含舵机与 5 V 降压，峰值可能超过 1 A）。

## 来源与验证

设计派生自 kissqy 的 [Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy) 香蕉取电板（文档见其 `hardware/BANANA-POWER.md`），上游仅有图纸文档、无 KiCad 工程。本板按上游实物板的板框（39.19 × 12.5 mm）、触点间距（33.8 mm）和 1.0 mm 板厚重画；按电池仓装配方案改为焊线输出，去掉上游的 AMP2.0 插座与输入电容，并新增总电源开关。上游原创设计资料采用 Personal Non-Commercial License（见其 `hardware/LICENSE`），归属保留于上游仓库。香蕉插头与自锁开关的焊盘、钻孔和封装尺寸均按常见实物尺寸预估，待实物核验。样件及整机联调待验证。

KiCad 9.0.9 与 10.0.8 的 ERC 均为 0 错误、0 告警；DRC（含原理图一致性检查）均为 0 错误、0 告警、0 未连接、0 原理图一致性问题。3D 预览已用 `scripts/export_hat.py --board banana-power-rev-a` 导出。
