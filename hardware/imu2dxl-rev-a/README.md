# GOUWUJI IMU2DXL Rev A

IMU2DXL 是独立的躯干姿态板，安装在电池背面附近的躯干安装位。GD32F303CCT6 通过 SPI 读取板上的 U3（LSM6DSV16X），并用 3.3 V 半双工单线 TTL 在舵机总线上应答。板框27.10 × 30.20 mm，双层，标称板厚 1.6 mm，安装孔沿用参考设计。

[KiCad 工程](imu_to_dxl.kicad_pro) · [原理图](imu_to_dxl.kicad_sch) · [PCB](imu_to_dxl.kicad_pcb) · [整板 3D](../models/gowuji-imu2dxl-rev-a.stl) · [顶面预览](../models/gowuji-imu2dxl-rev-a.png)

正面丝印标出「姿态板」「舵机总线」（CN2）和「调试灯」（LED1）。背面标出「构物纪」「躯干姿态板 A 版」「舵机总线」「烧录」（H2）和「串口」（H1）。板上 LED1 由 MCU 的 `DEBUG_LED` 信号控制。

## 接线与固件

| 接口 | 针序 |
| --- | --- |
| CN2 AMP2.0，CJT A2007WV-3P（C225336） | 1 GND、2 +BATT、3 TTL DATA |
| H2 SWD 焊盘 | 1 NRST、2 3.3 V 参考、3 GND、4 SWDIO、5 SWCLK |
| H1 调试 UART 焊盘 | 1 3.3 V、2 GND、3 本板 RX、4 本板 TX |

CN2 与 [HAT Rev B J15](../hat-rev-b/README.md#imu-与接线) 同针序，通过躯干 DXL Hub 接入共用总线。CN2 的 2 脚接电池轨，板载稳压提供 3.3 V 和 1.8 V。参考板给出的输入电压范围为 5–36 V，整机接入电压按所用电池、HAT 与舵机的共同规格确定。按各板的 1 脚标记核对插头。

MCU、IMU 方向、SPI、SWD 与总线电气网络沿用 jyg9 的参考板。可使用其固件先通过 H2 烧录，再在台架上用 1 Mbps 半双工 TTL 读节点 ID 200，并核对静止姿态、转轴、数据更新和同总线舵机通信。使用飞特时，主机驱动与固件的 FeeTech 寄存器配置须匹配。 [参考固件与烧录步骤](https://github.com/jyg9/microduck-community-kit/tree/3b68c5513d3a2b51f65b05963805c3bd33a84d87/firmware/v1)

## 来源与验证

基于 jyg9 的 `imu_to_dxl`，固定提交为 `3b68c5513d3a2b51f65b05963805c3bd33a84d87`。GOUWUJI 于 2026-11-30 将原互选插座收敛为一个 CJT AMP2.0，调整 CN2 针号以统一线束，补齐 KiCad 项目库、ERC 供电标志和空脚标记，并以 KiCad 标准封装模型补足 3D 预览。线束改版后的样件和整机联调待验证。衍生硬件沿用 CERN-OHL-P-2.0。 [jyg9 硬件源文件](https://github.com/jyg9/microduck-community-kit/tree/3b68c5513d3a2b51f65b05963805c3bd33a84d87/hardware/imu_to_dxl) · [上游硬件许可](LICENCE.txt)

KiCad 9.0.9 的 ERC 为 0 错误、18 条参考图纸悬线告警。DRC 为 0 错误、22 条告警、0 未连接、0 原理图一致性问题。DRC 告警涉及服务焊盘过孔、丝印与焊盘、两处接地热焊盘及一处封装库差异。
