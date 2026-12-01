# MicroDuck 板卡与 3D 模型

| 板卡 | CAD 来源 | 3D |
| --- | --- | --- |
| [GOUWUJI HAT Rev C 布局稿](hat-rev-c/README.md) | 从 Rev B 派生，按 kissqy/Microduck-kissqy 的 HAT 布局重排；背面放 J4 和 C19，躯干姿态仍由独立 IMU2DXL 采集 | [STL](models/gowuji-hat-rev-c-layout.stl) · [正面](models/gowuji-hat-rev-c-layout.png) · [背面](models/gowuji-hat-rev-c-layout-back.png) |
| [GOUWUJI HAT Rev B](hat-rev-b/README.md) | 本仓库 Rev A 的 KiCad 工程派生，删除头部 BMI088 支路 | [STL](models/gowuji-hat-rev-b.stl) · [顶视](models/gowuji-hat-rev-b.png) |
| [GOUWUJI IMU2DXL Rev A](imu2dxl-rev-a/README.md) | jyg9 的 [imu_to_dxl KiCad 工程](https://github.com/jyg9/microduck-community-kit/tree/3b68c5513d3a2b51f65b05963805c3bd33a84d87/hardware/imu_to_dxl)，改用统一 AMP2.0 接口。U3（LSM6DSV16X）用于躯干姿态 | [STL](models/gowuji-imu2dxl-rev-a.stl) · [顶视](models/gowuji-imu2dxl-rev-a.png) |
| [GOUWUJI BANANA Rev A 香蕉取电板](banana-power-rev-a/README.md) | 派生自 kissqy 的香蕉取电板（仅文档、无工程），按上游实物板框与触点间距重画，按 GOUWUJI 针序接线并新增自锁总电源开关和输入电容 | [STL](models/gowuji-banana-power-rev-a.stl) · [顶视](models/gowuji-banana-power-rev-a.png) |

## Robot HAT B1 与 BMI088

GOUWUJI Rev A 基于 B1，采用单个 AMP2.0 3P 舵机座和两个 HP1.25 两针直插音频座。接口功能使用中文丝印。奶油色阻焊来自 MicroDuck Cream 配色，顶面预览包含构物纪丝印和五只不同配色的 MicroDuck。[Rev A 接口、针脚和验证记录](hat-rev-a/README.md) · [Rev A 整板 3D](models/gowuji-hat-rev-a.stl) · [顶面彩色预览](models/gowuji-hat-rev-a-front.png)

这里的模型来自 Pollen Robotics 的 **RPI Robot HAT B1**。B1 KiCad 板图将 BMI088 标为 `U11`。Microduck 上游把 `zero3` 原型的头部 IMU 描述为 HAT 上的 BMI088，`beta` 的头部 IMU 则是面板上的 LSM6DSV16X。[B1 KiCad 板图](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3/elec_RPI_Robot_HAT.kicad_pcb) · [Microduck 硬件说明](https://github.com/pollen-robotics/microduck/blob/4024f6ee4373d38ac0a60a79157bcfb57642be9c/robotd/src/head_imu.rs)

| 文件 | 导出内容 |
| --- | --- |
| [robot-hat-b1.stl](models/robot-hat-b1.stl) | 整板，保留 STEP 的装配坐标。导出时移除了 STEP 中用于配合参考的 Raspberry Pi Zero 2 W 子装配。 |
| [bmi088-u11.stl](models/bmi088-u11.stl) | U11 封装，使用零件的局部坐标。 |
| [robot-hat-b1.png](models/robot-hat-b1.png) | 整板渲染，橙色高亮标出 U11。 |

STL 坐标单位按毫米解释，用于三维查看。原理图、PCB 和生产资料见 Pollen Robotics 的硬件仓库。[Robot HAT B1 源文件](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/tree/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3)

## 重新生成

HAT Rev B、HAT Rev C 布局稿、IMU2DXL Rev A 和 BANANA Rev A 从各自的 KiCad PCB 原生导出 STL 和预览图。需要 KiCad 9 及其标准 3D 模型。STL 转为二进制格式，保留 KiCad 的毫米坐标。

```bash
python scripts/export_hat.py --board hat-rev-b
python scripts/export_hat.py --board hat-rev-c
python scripts/export_hat.py --board imu2dxl-rev-a
python scripts/export_hat.py --board banana-power-rev-a
```

在仓库根目录运行以下命令。脚本使用 CadQuery 和 VTK，从固定提交下载并校验官方 STEP 压缩包，再生成两个 STL 和预览图。

```bash
python -m pip install cadquery==2.8.0
python scripts/export_hat.py
```

也可以使用 `python scripts/export_hat.py --step <STEP文件路径>` 指向已解压的同版源文件。[官方 STEP 压缩包](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3/fab/ASE01187-B1_elec_RPI_Robot_HAT_STEP.zip)

Rev A 使用 `python scripts/export_hat.py --rev-a` 从 KiCad PCB 导出 STEP，再生成整板 STL。顶视图和斜视图按板框尺寸叠加全板彩印 SVG，斜视图用橙色标出 U11。重新生成需要 KiCad 9、CadQuery 2.8.0、Pillow 和 resvg-py 0.5.0。[彩印图稿及生产说明](hat-rev-a/README.md#阻焊与印刷)

B1 参考模型几何来自 **Pollen Robotics** 的 B1 CAD（提交 `4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3`）。本仓库对源装配进行了部件筛选、网格化和预览配色，派生模型沿用 Apache-2.0 许可证。[许可证](../LICENSE)

IMU2DXL 派生 CAD 与模型沿用参考工程的 [CERN-OHL-P-2.0](imu2dxl-rev-a/LICENCE.txt)。

BANANA 取电板派生自 kissqy 的 [Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy) 香蕉取电板，上游原创设计资料采用 Personal Non-Commercial License，归属保留于上游仓库。
