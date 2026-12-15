# GoB_Speed (GoB 分支版)

GoZ-alike tools for simple ZBrush<->Blender interchange.

本仓库是 GoB 的 **GoB_Speed 分支**：主版本号跟随上游主线，副版本号记录本分支的修改次数
（当前 `4.5.3-Speed.2`，基线上游 v4.5.3）。

版本号规则：`<主版本>-Speed.<副版本>`

* **主版本**（如 `4.5.3`）跟随上游 GoB 主线，上游发版后才更新
* **副版本**（`Speed.N`）是本分支自己的修改序号，从 `1` 开始递增
* 每次主版本跟随上游更新后，副版本重新从 `1` 开始计算
* 例：`4.5.3-Speed.2` 表示基于上游 `4.5.3` 的第 2 次分支修改

分支在保留上游全部功能的基础上额外提供：

* **S导入**：向量化 `.GoZ` 解析 + 批量写入网格，同规模下比原版导入快 1.3–1.4 倍，
  数据越大省得越多（实测 4 个 144 万顶点对象 / 340 MB：原版 8.04 s → S导入 6.00 s）
* **S导入时自动找回细分**：勾选「找回细分」后，导入完成即对每个对象重建 Multires
  较低层级（高模反推）并把视图层级压到 2，避免百万面对象一开视口就卡死；
  也可用「找回细分」命令对选中对象事后补做
* **临时数据管理**子面板：统计 GoZ 中转目录占用、按白名单清理临时文件
* 中文对象名、UV 按面配对的可靠性修复

更新日志与专项说明见 [`docs/`](docs/)：`docs/CHANGELOG.md` 为总日志。

## Features
You can transfer:
* Objects (only meshes)
* Polypainting
* UVs
* Mask
* FaceSets
* Polygroup
* Diffuse map
* Normal map
* Displacement map

## GoB Setup
1. Download the latest "Source code (zip)" from "Releases"
2. Open Blender and Navigate to Edit > Preferences > Get Extensions
3. Uninstall any previous version of GoB by locating it in your extensions list, opening the drop down menu on the right side, and clicking "uninstall".
4. Install GoB by clicking the drop down menu found in the top right of the extensions window, and selecting "install from disk".
5. Navigate to and select the zip file downloaded in step One.
6. Locate GoB in Edit > Preferences > Add-ons to configure your settings.


## Usage

**导入/导出按钮在主界面 3D 视图的 N 面板：**

> 3D 视图 → 按 `N` 打开侧栏 → 顶部选项卡 `GoB` → `GoB_Speed` 面板

同一组快捷按钮也会显示在 Blender 顶部信息栏右侧；如不需要，
可在「编辑 → 偏好设置 → 插件 → GoB_Speed → 选项」中关闭「显示顶部按钮」。

* **Export**：把所选网格对象导出到 ZBrush
* **Auto（自动导入）**：开关自动导入，ZBrush 通过 GoZ 发出的模型会自动载入 Blender
* **Import（手动导入）**：一次性导入最近一次从 ZBrush 发出的模型
* **S导入**：向量化高速导入（分支增强功能）

The addon adds Import/Export buttons to the **3D Viewport N-panel**
(`N` sidebar → `GoB` tab → `GoB_Speed` panel), and also to the top info bar
(the latter can be disabled in the add-on preferences).


# Acknowledgements
This script was originally written by user "Stunton" and posted [here on ZBrushCentral](http://www.zbrushcentral.com/showthread.php?127419-GoB-an-unofficial-GoZ-for-Blender).

It was also [posted on Blender's wiki](https://en.blender.org/index.php/Extensions:2.6/Py/Scripts/Import-Export/GoB_ZBrush_import_export) in the Import/Export Addons category, with the author listed as "ODe".

## 关联项目

- 原版 GoB（上游项目）：<https://github.com/JoseConseco/GoB>
- 原版 GoB 文档 Wiki：<https://github.com/JoseConseco/GoB/wiki>
- 本分支 GoB_Speed：<https://github.com/xieqsei/GoB_Speed>
