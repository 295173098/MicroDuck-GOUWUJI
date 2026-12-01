# GOUWUJI HAT Rev C 布局稿

Rev C 是 [HAT Rev B](../hat-rev-b/README.md) 的布局改版，参考 [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy) 的 HAT 排布。65.0 × 30.9 mm 板框、四层叠层、1.0 mm 标称板厚、J4 机械位置和四角安装孔沿用 Rev B。独立 [IMU2DXL Rev A](../imu2dxl-rev-a/README.md) 用于测量躯干姿态。

[KiCad 工程](elec_RPI_Robot_HAT.kicad_pro) · [PCB 布局](elec_RPI_Robot_HAT.kicad_pcb) · [正面](../models/gowuji-hat-rev-c-layout.png) · [背面](../models/gowuji-hat-rev-c-layout-back.png) · [STL](../models/gowuji-hat-rev-c-layout.stl)

正面左侧为 J15 AMP2.0 舵机接口和 J8，右边缘为 J6、J7，中央为 J5，底边为 J1 喇叭和 J2 外接麦克风。电源、舵机收发和音频编解码器/功放按参考板分区布置。J4 40 针排母保持在背面原位；C19（10 µF 63 V 电解电容）因正面空间不足暂放背面；DNP 的 U8（SIT3088E RS-485）置于正面右下。背面保留构物纪标识和主板接口丝印。TP2–TP4、FID1–FID3 随新布局移位。

C19 在背面靠近板子中部，装配前需核对与树莓派板载器件（SoC 散热器、USB/Ethernet 连接器）的机械间隙。若间隙不足，可改用 1206/1210 MLCC 或调整电源区布局。

J15 继续使用 CJT A2007WV-3P，1 脚 GND、2 脚 +BATT、3 脚 TTL DATA，和 IMU2DXL 的 CN2 对应。J1 喇叭及 J2 外接麦克风仍使用 CJT A1251WV-2P，针序见 [Rev B 接线说明](../hat-rev-b/README.md#imu-与接线)。

KiCad 9.0.9 的 ERC 为 0 错误、6 条符号库告警和 3 条封装库链接告警；DRC 为 0 错误、3 条库告警、0 原理图一致性问题。项目内 `fp-lib-table` 和 `sym-lib-table` 指向 KiCad 9 标准库，剩余告警来自 `LCSC_parts_lib`、`Library_Pollen` 和 `Mechanical`。新布线和铺铜待完成，当前有 273 处待连，样件及整机装配待验证。Rev C 为布局稿，生产文件将在布线和制板验证后导出。

源自 Pollen Robotics Robot HAT B1，沿用 [Apache-2.0](../../LICENSE)。
