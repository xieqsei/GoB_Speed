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


import os

import bpy
import bpy.utils.previews

from . import translations

# 先注册翻译，使后续模块导入时 iface_() 生成静态 UI 文本（尤其枚举项）
# 就能拿到当前界面语言，避免动态枚举回调在 Blender 5.x 下显示乱码。
translations.register()

from . import (gob_export,
               gob_import,
               gob_s_import,
               paths,
               preferences,
               temp_data,
               ui)

# 版本号规则（分支约定）：
#   完整版本 = <主版本>-<分支标识>.<副版本>
#   * 主版本（4.5.3）跟随上游 GoB 主线，上游发版后才更新；
#   * 副版本（Speed.N）是本分支自己的修改序号，从 1 开始递增；
#   * 每次主版本跟随上游更新后，副版本重新从 1 开始计算。
# 例：4.5.3-Speed.2 表示基于上游 4.5.3 的第 2 次分支修改。
# manifest 里的 version 必须是纯 X.Y.Z（扩展校验要求），分支标识与副版本
# 只体现在 bl_info 名称、版本字符串与面板/首选项显示上。
BRANCH_NAME = "GoB_Speed"
BRANCH_TAG = "Speed"
BRANCH_REVISION = 2
VERSION = (4, 5, 3)
VERSION_STRING = (
    f"{'.'.join(str(part) for part in VERSION)}-{BRANCH_TAG}.{BRANCH_REVISION}"
)

bl_info = {
    "name": "GoB_Speed",
    "description": """ZBrush 与 Blender 之间的 GoZ 式桥接（GoB 分支版 GoB_Speed）。
一键在 ZBrush 与 Blender 之间传输模型，简化工作流、提升效率。
GoB (for GoBlender) is an unofficial GoZ-like extension bridging ZBrush and Blender.""",
    "author": "ODe, JoseConseco, Daniel Grauer (kromar), Jamie Phipps (Boozebeard), xieqsei / GoB_Speed 分支",
    "version": (4, 5, 3),
    "blender": (4, 00, 0),
    "location": "In the info header / 3D Viewport > Sidebar > GoB",
    "doc_url": "https://github.com/xieqsei/GoB_Speed",
    "tracker_url": "https://github.com/xieqsei/GoB_Speed/issues",
    "category": "Import-Export",
}


classes = (
    gob_import.GoB_OT_import,
    gob_s_import.GoB_OT_s_import,
    gob_s_import.GoB_OT_s_recover_multires,
    gob_export.GoB_OT_export,
    ui.VIEW3D_PT_goB,
    temp_data.VIEW3D_PT_goB_temp_data,
    temp_data.GOB_OT_temp_scan,
    temp_data.GOB_OT_temp_clean,
    temp_data.GOB_OT_temp_open_folder,
    ui.GoB_OT_export_button,
    ui.GOB_OT_Popup,
    paths.GoB_OT_GoZ_Installer,
    preferences.GoB_Preferences,
)


def _scan_temp_data_on_startup():
    """启动后延迟统计一次中转目录，供子面板直接显示（只读，不删任何文件）。"""
    try:
        temp_data.scan_all()
    except Exception as error:
        print(f"GoB: 中转目录统计失败：{error}")
    return None


def register():
    try:
        translations.register()
    except Exception as error:
        print(f"GoB: 翻译注册失败：{error}")

    [bpy.utils.register_class(c) for c in classes]
    gob_s_import.register()
    temp_data.register_properties()

    global icons
    icons = bpy.utils.previews.new()
    icons_dir = os.path.join(os.path.dirname(__file__), "icons")
    icons.load("GOZ_SEND", os.path.join(icons_dir, "goz_send.png"), "IMAGE")
    icons.load(
        "GOZ_SYNC_ENABLED", os.path.join(icons_dir, "goz_sync_enabled.png"), "IMAGE"
    )
    icons.load(
        "GOZ_SYNC_DISABLED", os.path.join(icons_dir, "goz_sync_disabled.png"), "IMAGE"
    )

    icons.load("GOZ_SEND_FLAT", os.path.join(icons_dir, "goz_send_flat.png"), "IMAGE")
    icons.load("GOZ_SYNC_FLAT", os.path.join(icons_dir, "goz_sync_flat.png"), "IMAGE")

    ui.preview_collections["main"] = icons
    bpy.types.TOPBAR_HT_upper_bar.prepend(ui.draw_goz_buttons)

    if not bpy.app.timers.is_registered(_scan_temp_data_on_startup):
        bpy.app.timers.register(_scan_temp_data_on_startup, first_interval=1.0)


def unregister():

    if bpy.app.timers.is_registered(_scan_temp_data_on_startup):
        bpy.app.timers.unregister(_scan_temp_data_on_startup)

    for preferences.custom_icons in ui.preview_collections.values():
        bpy.utils.previews.remove(icons)
    ui.preview_collections.clear()

    bpy.types.TOPBAR_HT_upper_bar.remove(ui.draw_goz_buttons)

    temp_data.unregister_properties()
    gob_s_import.unregister()
    [bpy.utils.unregister_class(c) for c in classes]

    if bpy.app.timers.is_registered(gob_import.run_import_periodically):
        bpy.app.timers.unregister(gob_import.run_import_periodically)

    try:
        translations.unregister()
    except Exception as error:
        print(f"GoB: 翻译注销失败：{error}")
