# ##### BEGIN GPL LICENSE BLOCK #####
#
#  This program is free software; you can redistribute it and/or
#  modify it under the terms of the GNU General Public License
#  as published by the Free Software Foundation; either version 2
#  of the License, or (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software Foundation,
#  Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
#
# ##### END GPL LICENSE BLOCK #####

"""中英双语言支持。

源码统一以英文作为 msgid，这里提供简体中文翻译。Blender 会按当前
界面语言自动选择：中文界面显示中文，英文界面显示英文原文，从而实现
「跟随 Blender 语言设置」。切换语言后重新加载插件即可生效。
"""

import bpy

TRANSLATIONS = {
    "zh_HANS": {
        # ---- 首选项标签页 ----
        "Options": "选项",
        "Import": "导入",
        "Export": "导出",
        "Debug": "调试",
        "Troubleshooting": "故障排除",

        # ---- 通用路径 ----
        "ZBrush Path": "ZBrush 路径",
        "Select the ZBrush executable for this system. When empty, the system default .zsc association is used.":
            "选择当前系统的 ZBrush 程序；未指定时使用系统默认的 .zsc 文件关联程序。",
        "macOS ZBrush Path": "macOS ZBrush 路径",
        "Select the ZBrush app on macOS": "选择 macOS 上的 ZBrush 程序",
        "Windows ZBrush Path": "Windows ZBrush 路径",
        "Select the ZBrush executable on Windows": "选择 Windows 上的 ZBrush 可执行文件",
        "Show macOS Paths": "显示 macOS 路径",
        "Show Windows Paths": "显示 Windows 路径",
        "Search Pixologic Version": "查找 Pixologic 版本",
        "Prefer the Pixologic build of ZBrush over the Maxon build when searching. Disable this if the Maxon build is installed.":
            "启用时优先搜索 Pixologic 版 ZBrush 而不是 Maxon 版；安装的是 Maxon 版时请关闭。",
        "Custom Pixologic Public Path": "自定义 Pixologic 公共路径",
        "Use a custom Pixologic public path where ZBrush stores its GoZ configuration":
            "自定义 Pixologic 公共路径，ZBrush 在这里存放 GoZ 配置。",
        "Pixologic Public Path": "Pixologic 公共路径",
        "Set the Pixologic public path. It must be a valid folder ZBrush can access (default C:\\Users\\Public\\Pixologic).":
            "设置 Pixologic 公共路径，必须是 ZBrush 可访问的有效文件夹（默认 C:\\Users\\Public\\Pixologic）。",
        "macOS Pixologic Public Path": "macOS Pixologic 公共路径",
        "The Pixologic public folder used by ZBrush on macOS": "macOS 上 ZBrush 使用的 Pixologic 公共文件夹",
        "Windows Pixologic Public Path": "Windows Pixologic 公共路径",
        "The Pixologic public folder used by ZBrush on Windows": "Windows 上 ZBrush 使用的 Pixologic 公共文件夹",
        "Project Path": "项目路径",
        "Folder where ZBrush and Blender exchange exported content": "ZBrush 与 Blender 存放导出内容的文件夹",
        "macOS Project Path": "macOS 项目路径",
        "Folder where ZBrush and Blender exchange files on macOS": "macOS 上 ZBrush 与 Blender 交换文件的文件夹",
        "Windows Project Path": "Windows 项目路径",
        "Folder where ZBrush and Blender exchange files on Windows": "Windows 上 ZBrush 与 Blender 交换文件的文件夹",
        "Clean Project Files": "清理项目文件",
        "Clear temporary files in the project path before export to keep the GoZ bridge clean and save SSD space":
            "导出前清空项目路径中的中转文件，保持 GoZ 桥接干净、少占 SSD。",

        # ---- 缩放与轴向 ----
        "Scale": "缩放",
        "Choose how scale is converted between Blender and ZBrush": "选择 Blender 与 ZBrush 之间的缩放换算方式",
        "Manual": "手动",
        "Scale using a manual factor": "使用手动因子缩放",
        "Blender Units": "Blender 单位",
        "Convert scale using Blender units": "按 Blender 的单位缩放换算",
        "ZBrush Units": "ZBrush 单位",
        "Scale a single object to ZBrush units": "把单个对象缩放到 ZBrush 单位",
        "ZBrush Scale": "ZBrush 缩放",
        "Target ZBrush scale": "目标 ZBrush 缩放",
        "Scale Factor": "缩放因子",
        "Change the scale in ZBrush": "在 ZBrush 中改变缩放",
        "Flip X Axis": "翻转 X 轴",
        "Flip the X axis (before remapping)": "翻转 X 轴（在重映射之前）",
        "Flip Y Axis": "翻转 Y 轴",
        "Flip the Y axis (before remapping)": "翻转 Y 轴（在重映射之前）",
        "Flip Z Axis": "翻转 Z 轴",
        "Flip the Z axis (before remapping)": "翻转 Z 轴（在重映射之前）",
        "Remap X Axis": "重映射 X 轴",
        "Remap the X axis to another axis": "把 X 轴重映射到其他轴",
        "Keep X as X": "保持 X 为 X",
        "Map X to Y": "把 X 映射到 Y",
        "Map X to Z": "把 X 映射到 Z",
        "Remap Y Axis": "重映射 Y 轴",
        "Remap the Y axis to another axis": "把 Y 轴重映射到其他轴",
        "Map Y to X": "把 Y 映射到 X",
        "Keep Y as Y": "保持 Y 为 Y",
        "Map Y to Z": "把 Y 映射到 Z",
        "Remap Z Axis": "重映射 Z 轴",
        "Remap the Z axis to another axis": "把 Z 轴重映射到其他轴",
        "Map Z to X": "把 Z 映射到 X",
        "Map Z to Y": "把 Z 映射到 Y",
        "Keep Z as Z": "保持 Z 为 Z",

        # ---- 按钮外观 ----
        "Show Top Buttons": "显示顶部按钮",
        "Show the export/import shortcut buttons in the Blender top bar":
            "在 Blender 顶部栏显示导出/导入快捷按钮",
        "Show Top Button Text": "显示顶部按钮文本",
        "Show text on the top bar Import/Export buttons": "在顶部栏的导出/导入按钮上显示文字",
        "Use Flat Icons": "使用扁平图标",
        "Use flat icons without color": "使用不带颜色的扁平图标",
        "UV Flip X": "UV 翻转 X",
        "UV Flip Y": "UV 翻转 Y",

        # ---- 导出选项 ----
        "Modifiers": "修改器",
        "Modifier handling": "修改器处理方式",
        "Apply & Export": "导出并应用",
        "Apply modifiers in Blender then export to ZBrush": "在 Blender 中应用修改器后导出到 ZBrush",
        "Export Only": "仅导出",
        "Export the modifier result to ZBrush without applying it in Blender":
            "把修改器结果导出到 ZBrush，但不在 Blender 中应用",
        "Ignore": "忽略",
        "Do not export modifiers": "不导出修改器",
        "Polygroups": "多边形组",
        "Create polygroups": "创建多边形组",
        "From Face Sets": "来自面集",
        "Create polygroups from face sets": "从面集创建多边形组",
        "From Materials": "来自材质",
        "Create polygroups from materials": "从材质创建多边形组",
        "From Vertex Groups": "来自顶点组",
        "Create polygroups from vertex groups": "从顶点组创建多边形组",
        "None": "无",
        "Do not create polygroups": "不创建多边形组",
        "Weight Threshold": "权重阈值",
        "Only vertex weights above the threshold are converted to polygroups":
            "只有高于阈值的顶点权重才会转换为多边形组",
        "Mask": "蒙版",
        "Mask export mode": "蒙版导出方式",
        "From Sculpt Mask": "来自雕刻模式蒙版",
        "Use the sculpt mode mask": "使用雕刻模式的蒙版",
        "From Vertex Group": "来自顶点组",
        "Use a vertex group as the mask": "使用顶点组作为蒙版",
        "Do not export the mask": "不导出蒙版",
        "Remove Internal Faces": "删除内部面",
        "Remove internal faces whose edges are used by more than 2 faces":
            "删除所有边都被 2 个以上面使用的内部面",
        "Merge Curve, Surface, Text and Meta Vertices": "合并曲线、曲面、文字与元对象顶点",
        "Merge vertices within the threshold in SURFACE, CURVE, FONT and META objects":
            "合并 SURFACE、CURVE、FONT、META 类型对象中距离在阈值内的顶点",
        "Vertex Merge Threshold": "顶点合并阈值",
        "Vertex merge threshold": "顶点合并阈值",
        "Run ZBrush": "运行 ZBrush",
        "Launch ZBrush after exporting from Blender": "从 Blender 导出后启动 ZBrush",

        # ---- 导入选项 ----
        "Update Interval": "更新间隔",
        "Interval in seconds to check GoZ_ObjectList.txt for changes":
            "检测 GoZ_ObjectList.txt 变化的时间间隔（秒）",
        "Material": "材质",
        "Material creation method": "材质创建方式",
        "From Textures": "来自纹理",
        "Create material inputs from textures": "从纹理创建材质输入",
        "From Polypaint": "来自多边形绘制",
        "Create materials from polypaint": "从多边形绘制创建材质",
        "Create materials from polygroups": "从多边形组创建材质",
        "Do not create extra material inputs": "不创建额外的材质输入",
        "Import Button Mode": "导入按钮方式",
        "Manual mode: press the import button after each send from ZBrush":
            "手动模式：每次从 ZBrush 发送模型后都要按一次导入按钮",
        "Automatic": "自动",
        "Automatic mode": "自动模式",
        "Import the mask as a vertex group": "把蒙版导入为顶点组",
        "UV Map": "UV 贴图",
        "Import the UV map from ZBrush": "从 ZBrush 导入 UV 贴图",
        "Set the UV map name": "设置 UV 贴图名称",
        "Subdivision": "细分",
        "Import subdivision levels": "导入细分级别",
        "Polypaint": "多边形绘制",
        "Import polypaint as vertex colors": "把多边形绘制导入为顶点颜色",
        "Vertex Color": "顶点颜色",
        "Set the vertex color layer name": "设置顶点颜色图层名称",
        "Import polygroup data": "导入多边形组数据",
        "Polygroups to Vertex Groups": "多边形组转顶点组",
        "Import polygroups as vertex groups": "把多边形组导入为顶点组",
        "Polygroups to Face Sets": "多边形组转面集",
        "Import polygroups as face sets": "把多边形组导入为面集",
        "Base Color": "基础颜色",
        "Set the base color texture suffix": "设置基础颜色贴图后缀",
        "Displacement Map": "置换贴图",
        "Set the displacement map suffix": "设置置换贴图后缀",
        "Normal Map": "法线贴图",
        "Set the normal map suffix": "设置法线贴图后缀",

        # ---- 调试 ----
        "Debug: Profiling": "调试：性能分析",
        "Print timing info to the console. Slows down GoZ transfer when enabled!":
            "在控制台输出计时信息，启用后会减慢 GoZ 传输速度！",
        "Debug: Output": "调试：输出",
        "Print debug info to the console. Slows down GoZ transfer when enabled!":
            "在控制台输出调试信息，启用后会减慢 GoZ 传输速度！",

        # ---- 首选项面板小节 ----
        "GoB General Options": "GoB 通用选项",
        "System Paths": "系统路径",
        "Prefer Pixologic installation": "优先使用 Pixologic 安装版",
        "GoB Import Options": "GoB 导入选项",
        "GoB Export Options": "GoB 导出选项",
        "GoB Troubleshooting": "GoB 故障排除",
        "Install GoZ": "安装 GoZ",

        # ---- 作者与链接 ----
        "Author": "作者",
        "Report Issue": "反馈问题",

        # ---- 3D 视图面板 / 操作符 ----
        "Export to ZBrush": "导出到 ZBrush",
        "Export selected objects to ZBrush\nLeft click: as a subtool\nSHIFT/CTRL/ALT + Left click: as a tool":
            "将所选对象导出到 ZBrush\n左键：作为子工具\nSHIFT/CTRL/ALT + 左键：作为工具",
        "S Import": "S导入",
        "S Import Options:": "s导入选项：",
        "Import Overwrite": "导入覆盖",
        "Recover Subdivision": "找回细分",
        "Hide Modifiers": "隐藏修改器",
        "Auto": "自动",
        "GoB: Zbrush Path not found!": "GoB：未找到 ZBrush 路径！",
        "Search for ZBrush at the given path or the default installation folder, and ask the user to enter a path if not found":
            "在指定路径或默认安装目录中查找 ZBrush，如果未找到，则提示用户手动输入路径",
        "Please set the ZBrush path in the add-on preferences": "请在插件首选项中设置 ZBrush 路径",
        "Set the ZBrush path in the add-on preferences": "在插件首选项中设置 ZBrush 路径",

        # ---- 临时数据管理 ----
        "Exchange Directory + GoZBrush": "交换目录 + GoZBrush",
        "Clean both temporary locations": "同时清理两个中转位置",
        "Exchange Directory Only": "仅交换目录",
        "Only clean temporary files in GoZProjects/Default": "只清理 GoZProjects/Default 里的中转文件",
        "GoZBrush Only": "仅 GoZBrush",
        "Only clean temporary files in GoZBrush": "只清理 GoZBrush 里的中转文件",
        "Exchange Directory": "交换目录",
        "Keep Duration": "保留时长",
        "Only clean temporary files older than this duration to avoid deleting files in use":
            "只清理修改时间早于该时长的临时文件，避免删除正在使用的中转文件",
        "Clean Scope": "清理范围",
        "Choose which temporary directory to clean": "选择要清理的中转目录",
        "Count Temporary Directories": "统计中转目录",
        "Count the size of the exchange directory and GoZBrush, and the cleanable temporary files":
            "统计交换目录与 GoZBrush 的占用大小，以及其中可清理的临时文件",
        "Clean Temporary Files": "清理临时文件",
        "Delete .GoZ/.ztl/.ztn/.bmp temporary files in temporary directories (keeps configs and executables)":
            "删除中转目录中的 .GoZ/.ztl/.ztn/.bmp 临时文件（保留配置与可执行文件）",
        "Open Directory": "打开目录",
        "Open this temporary directory in the system file manager": "在系统文件管理器中打开该中转目录",
        "Directory": "目录",
        "The GoZBrush directory of ZBrush": "ZBrush 的 GoZBrush 目录",
        "Temporary Data": "临时数据管理",
        "Temporary directories not scanned yet": "尚未统计中转目录",
        "No temporary files": "无临时文件",
        "Open": "打开",
        "Scan Size": "统计大小",
        "Clean Options:": "清理选项：",
        "Scope": "范围",
        "Keep Duration (Hours)": "保留时长（小时）",
        "Total": "总计",
        "files": "个文件",
        "Cleanable": "可清理",
        "Scanned at": "统计时间",
        "Delete": "将删除",
        "free": "释放",
        "Only .GoZ / .ztl / .ztn / .bmp are removed": "只删除 .GoZ / .ztl / .ztn / .bmp",
        "GoZ config, GoZ_Config.bak and executables are untouched":
            "GoZ 配置、GoZ_Config.bak 与可执行文件不受影响",
        "Directory not found": "目录不存在",
    },
}


def _to_blender_table(dictionary):
    """把 {locale: {msgid: msgstr}} 转成 Blender 5.x 要求的
    {locale: {(msgctxt, msgid): msgstr}} 形式。

    新版本对翻译表的键做了严格校验：键必须是 (上下文, 原文) 元组，
    纯字符串键会被整条跳过，因此这里统一补上 None 上下文。
    """

    return {
        locale: {(None, msgid): msgstr for msgid, msgstr in messages.items()}
        for locale, messages in dictionary.items()
    }


def register():
    table = _to_blender_table(TRANSLATIONS)
    try:
        bpy.app.translations.register(__package__, table)
    except ValueError:
        # 热重载或重复启用时，旧缓存仍占用本插件的翻译域，先清理再注册。
        bpy.app.translations.unregister(__package__)
        bpy.app.translations.register(__package__, table)


def unregister():
    try:
        bpy.app.translations.unregister(__package__)
    except ValueError:
        pass
