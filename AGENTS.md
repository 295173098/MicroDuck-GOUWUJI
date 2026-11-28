# AGENTS.md

## 项目范围

- 根目录 `README.md` 是项目入口。用户可从该文件直接打开 Robot HAT 和 BMI088 的 GitHub 3D 视图。
- `hardware/README.md` 记录 CAD 的上游仓库、版本、源文件和本仓库的导出说明。引用 Microduck 硬件时写明板卡版本及 IMU 的位置或用途。
- 上游参考模型使用 Pollen Robotics 的 Robot HAT B1，传感器是板载 `U11`（BMI088）。GOUWUJI HAT Rev A 的工程和接线资料位于 `hardware/hat-rev-a/`。涉及硬件时标明版本。
- Rev A 的 AMP2.0 指飞特 3 针 TTL 线束规格。J15 板端采用 CJT `A2007WV-3P`（C225336），单排 3 针，间距 2.00 mm。
- 喇叭 J1 和外接麦克风 J2 均使用 CJT `A1251WV-2P`（C225090），1.25 mm、2 针垂直通孔封装。
- Rev A 顶层接口丝印使用中文，J15 为「AMP2.0-舵机接口」，J1 为「喇叭」，J2 为「麦克风」。

## 当前进度（2026-11-29）

- Rev A 已完成 KiCad 工程、接线说明和 3D 导出。四层板尺寸为 65.0 × 30.9 mm，标称板厚 1.0 mm。J15 的 2 脚为 `+BATT`，给板上的 5 V 降压电路供电。针脚和首次上电步骤见 [Rev A 说明](hardware/hat-rev-a/README.md)。
- 顶面已加入构物纪丝印和全板五色 MicroDuck 图案。四只使用实物参考图，第五只由实物图镜像调色。仓库包含 [1∶1 彩印 SVG](hardware/hat-rev-a/microduck-color-print.svg)、[顶视预览](hardware/models/gowuji-hat-rev-a-front.png) 和 [标出 U11 的斜视预览](hardware/models/gowuji-hat-rev-a.png)。
- KiCad 9.0.9 验证结果为 ERC 0 错误及 6 条库告警，DRC 0 错误及 3 条库告警，0 未连接，0 原理图一致性问题。已核对 J15、J1、J2 的针脚和钻孔。样件的装配、上电和整机功能待验证。
- 计划打样 5 片。已在本地导出 KiCad 原生 Gerber、钻孔和 1∶1 彩印 PNG。嘉立创 EDA 转换件报告网表不一致，彩印专用层与原生制板文件的组合尚待工厂核验。当前未提交订单、未付款。

## 修改与验证

- 修改 CAD 来源或预览时更新 `scripts/export_hat.py` 和 `hardware/README.md`，并从源 STEP 重新生成 `hardware/models/` 下的文件。
- 维持 STL 的毫米坐标和 GitHub 可预览的文件尺寸。确认整板保留 U11 的装配位置，独立封装使用零件局部坐标。
- 生成后打开预览图，确认橙色高亮位于 U11。检查 README 相对链接、STL 可读取性，并运行 `git diff --check`。
- Rev A 改版后运行 KiCad ERC、带原理图一致性检查的 DRC，核对 J15、J1 和 J2 的针脚，并用 `scripts/export_hat.py --rev-a` 更新 3D 模型。
- 保留上游许可和归属。仅将发布所需的文档、脚本及生成文件提交到仓库。
