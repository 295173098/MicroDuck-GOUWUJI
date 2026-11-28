# Robot HAT B1 与 BMI088

GOUWUJI Rev A 基于 B1，采用单个 AMP2.0 3P 舵机座和两个 HP1.25 两针直插音频座。接口功能使用中文丝印。奶油色阻焊来自 MicroDuck Cream 配色，顶面预览包含构物纪丝印和五只不同配色的 MicroDuck。[Rev A 接口、针脚和验证记录](hat-rev-a/README.md) · [Rev A 整板 3D](models/gowuji-hat-rev-a.stl) · [顶面彩色预览](models/gowuji-hat-rev-a-front.png)

这里的模型来自 Pollen Robotics 的 **RPI Robot HAT B1**。B1 KiCad 板图将 BMI088 标为 `U11`。Microduck 上游把 `zero3` 原型的头部 IMU 描述为 HAT 上的 BMI088，`beta` 的头部 IMU 则是面板上的 LSM6DSV16X。[B1 KiCad 板图](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3/elec_RPI_Robot_HAT.kicad_pcb) · [Microduck 硬件说明](https://github.com/pollen-robotics/microduck/blob/4024f6ee4373d38ac0a60a79157bcfb57642be9c/robotd/src/head_imu.rs)

| 文件 | 导出内容 |
| --- | --- |
| [robot-hat-b1.stl](models/robot-hat-b1.stl) | 整板，保留 STEP 的装配坐标。导出时移除了 STEP 中用于配合参考的 Raspberry Pi Zero 2 W 子装配。 |
| [bmi088-u11.stl](models/bmi088-u11.stl) | U11 封装，使用零件的局部坐标。 |
| [robot-hat-b1.png](models/robot-hat-b1.png) | 整板渲染，橙色高亮标出 U11。 |

STL 坐标单位按毫米解释，用于三维查看。原理图、PCB 和生产资料见 Pollen Robotics 的硬件仓库。[Robot HAT B1 源文件](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/tree/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3)

## 重新生成

在仓库根目录运行以下命令。脚本使用 CadQuery 和 VTK，从固定提交下载并校验官方 STEP 压缩包，再生成两个 STL 和预览图。

```bash
python -m pip install cadquery==2.8.0
python scripts/export_hat.py
```

也可以使用 `python scripts/export_hat.py --step <STEP文件路径>` 指向已解压的同版源文件。[官方 STEP 压缩包](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3/fab/ASE01187-B1_elec_RPI_Robot_HAT_STEP.zip)

Rev A 使用 `python scripts/export_hat.py --rev-a` 从 KiCad PCB 导出 STEP，再生成整板 STL。顶视图和斜视图按板框尺寸叠加全板彩印 SVG，斜视图用橙色标出 U11。重新生成需要 KiCad 9、CadQuery 2.8.0、Pillow 和 resvg-py 0.5.0。[彩印图稿及生产说明](hat-rev-a/README.md#阻焊与印刷)

模型几何来自 **Pollen Robotics** 的 B1 CAD（提交 `4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3`）。本仓库对源装配进行了部件筛选、网格化和预览配色，派生模型沿用 Apache-2.0 许可证。[许可证](../LICENSE)
