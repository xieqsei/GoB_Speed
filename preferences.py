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


"""Addon preferences"""

import os
import platform

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, StringProperty
from bpy.types import AddonPreferences
from bpy.app.translations import pgettext_iface as iface_

from . import paths, ui, utils

REPOSITORY_URL = "https://github.com/xieqsei/GoB_Speed"
ISSUE_URL = f"{REPOSITORY_URL}/issues"
AUTHOR_NAMES = (
    "ODe, JoseConseco, Daniel Grauer (kromar), "
    "Jamie Phipps (Boozebeard), xieqsei"
)

# 枚举项使用静态列表：在翻译注册之后于模块导入时求值一次，
# 避免动态回调在 Blender 5.x 中显示非 ASCII 乱码。
preferences_tabs = [
    ("OPTIONS", iface_("Options"), ""),
    ("IMPORT", iface_("Import"), ""),
    ("EXPORT", iface_("Export"), ""),
    ("DEBUG", iface_("Debug"), ""),
    ("HELP", iface_("Troubleshooting"), ""),
]

SCALE_ITEMS = [
    ("MANUAL", iface_("Manual"), iface_("Scale using a manual factor")),
    ("BUNITS", iface_("Blender Units"), iface_("Convert scale using Blender units")),
    ("ZUNITS", iface_("ZBrush Units"), iface_("Scale a single object to ZBrush units")),
]

REMAP_X_ITEMS = [
    ("X", "X", iface_("Keep X as X")),
    ("Y", "Y", iface_("Map X to Y")),
    ("Z", "Z", iface_("Map X to Z")),
]

REMAP_Y_ITEMS = [
    ("X", "X", iface_("Map Y to X")),
    ("Y", "Y", iface_("Keep Y as Y")),
    ("Z", "Z", iface_("Map Y to Z")),
]

REMAP_Z_ITEMS = [
    ("X", "X", iface_("Map Z to X")),
    ("Y", "Y", iface_("Map Z to Y")),
    ("Z", "Z", iface_("Keep Z as Z")),
]

EXPORT_MODIFIERS_ITEMS = [
    (
        "APPLY_EXPORT",
        iface_("Apply & Export"),
        iface_("Apply modifiers in Blender then export to ZBrush"),
    ),
    (
        "ONLY_EXPORT",
        iface_("Export Only"),
        iface_("Export the modifier result to ZBrush without applying it in Blender"),
    ),
    ("IGNORE", iface_("Ignore"), iface_("Do not export modifiers")),
]

EXPORT_POLYGROUPS_ITEMS = [
    ("FACE_SETS", iface_("From Face Sets"), iface_("Create polygroups from face sets")),
    ("MATERIALS", iface_("From Materials"), iface_("Create polygroups from materials")),
    (
        "VERTEX_GROUPS",
        iface_("From Vertex Groups"),
        iface_("Create polygroups from vertex groups"),
    ),
    ("NONE", iface_("None"), iface_("Do not create polygroups")),
]

EXPORT_MASK_ITEMS = [
    ("SCULPT_MASK", iface_("From Sculpt Mask"), iface_("Use the sculpt mode mask")),
    ("VERTEX_GROUP_MASK", iface_("From Vertex Group"), iface_("Use a vertex group as the mask")),
    ("NONE", iface_("None"), iface_("Do not export the mask")),
]

IMPORT_MATERIAL_ITEMS = [
    ("TEXTURES", iface_("From Textures"), iface_("Create material inputs from textures")),
    ("POLYPAINT", iface_("From Polypaint"), iface_("Create materials from polypaint")),
    ("POLYGROUPS", iface_("From Polygroups"), iface_("Create materials from polygroups")),
    ("NONE", iface_("None"), iface_("Do not create extra material inputs")),
]

IMPORT_METHOD_ITEMS = [
    (
        "MANUAL",
        iface_("Manual"),
        iface_("Manual mode: press the import button after each send from ZBrush"),
    ),
    ("AUTOMATIC", iface_("Automatic"), iface_("Automatic mode")),
]

MACOS_PIXOLOGIC_PATH = "/Users/Shared/Pixologic"
WINDOWS_PIXOLOGIC_PATH = os.path.join(
    os.environ.get("PUBLIC", "C:/Users/Public"), "Pixologic"
).replace("\\", "/")
MACOS_PROJECT_PATH = f"{MACOS_PIXOLOGIC_PATH}/GoZProjects/Default/"
WINDOWS_PROJECT_PATH = f"{WINDOWS_PIXOLOGIC_PATH}/GoZProjects/Default/"


def branch_version_string():
    """当前插件版本字符串（含分支标识），统一从 utils.gob_version() 取。"""

    return utils.gob_version()


class GoB_Preferences(AddonPreferences):
    bl_idname = __package__
    tabs: EnumProperty(name="Tabs", items=preferences_tabs, default="OPTIONS")

    def on_x_axis_remap_change(self, context):
        x_axis = self.remap_x_axis
        if x_axis == self.remap_y_axis:
            if x_axis != "X":
                self.remap_y_axis = "X"
            else:
                self.remap_y_axis = "Y"
        if x_axis == self.remap_z_axis:
            if x_axis != "X":
                self.remap_z_axis = "X"
            else:
                self.remap_z_axis = "Z"
        else:
            pass

    def on_y_axis_remap_change(self, context):
        y_axis = self.remap_y_axis
        if y_axis == self.remap_x_axis:
            if y_axis != "Y":
                self.remap_x_axis = "Y"
            else:
                self.remap_x_axis = "X"
        if y_axis == self.remap_z_axis:
            if y_axis != "Y":
                self.remap_z_axis = "Y"
            else:
                self.remap_z_axis = "Z"
        else:
            pass

    def on_z_axis_remap_change(self, context):
        z_axis = self.remap_z_axis
        if z_axis == self.remap_x_axis:
            if z_axis != "Z":
                self.remap_x_axis = "Z"
            else:
                self.remap_x_axis = "X"
        if z_axis == self.remap_y_axis:
            if z_axis != "Z":
                self.remap_y_axis = "Z"
            else:
                self.remap_y_axis = "Y"
        else:
            pass

    # GLOBAL
    zbrush_exec: StringProperty(
        name="ZBrush Path",
        description="Select the ZBrush executable for this system. "
        "When empty, the system default .zsc association is used.",
        subtype="FILE_PATH",
        default="",
    )

    zbrush_exec_macos: StringProperty(
        name="macOS ZBrush Path",
        description="Select the ZBrush app on macOS",
        subtype="FILE_PATH",
        default="",
    )
    zbrush_exec_windows: StringProperty(
        name="Windows ZBrush Path",
        description="Select the ZBrush executable on Windows",
        subtype="FILE_PATH",
        default="",
    )

    show_macos_paths: BoolProperty(
        name="Show macOS Paths",
        default=False,
        options={"SKIP_SAVE"},
    )
    show_windows_paths: BoolProperty(
        name="Show Windows Paths",
        default=True,
        options={"SKIP_SAVE"},
    )

    use_pixologic_path: BoolProperty(
        name="Search Pixologic Version",
        description="Prefer the Pixologic build of ZBrush over the Maxon build "
        "when searching. Disable this if the Maxon build is installed.",
        default=False,
    )  # Default: False

    custom_pixologoc_path: BoolProperty(
        name="Custom Pixologic Public Path",
        description="Use a custom Pixologic public path where ZBrush stores its "
        "GoZ configuration",
        default=False,
    )  # Default: False

    if platform.system() == "Windows":
        PATH_GOZ = os.path.join(os.environ["PUBLIC"], "Pixologic")
    elif platform.system() == "Darwin":  # osx
        PATH_GOZ = os.path.join("/", "Users", "Shared", "Pixologic")
    else:
        PATH_GOZ = False

    pixologoc_path: StringProperty(
        name="Pixologic Public Path",
        description="Set the Pixologic public path. It must be a valid folder "
        "ZBrush can access (default C:\\Users\\Public\\Pixologic).",
        subtype="DIR_PATH",
        default=PATH_GOZ,
    )  # Default: PATH_GOZ

    pixologoc_path_macos: StringProperty(
        name="macOS Pixologic Public Path",
        description="The Pixologic public folder used by ZBrush on macOS",
        subtype="DIR_PATH",
        default=MACOS_PIXOLOGIC_PATH,
    )
    pixologoc_path_windows: StringProperty(
        name="Windows Pixologic Public Path",
        description="The Pixologic public folder used by ZBrush on Windows",
        subtype="DIR_PATH",
        default=WINDOWS_PIXOLOGIC_PATH,
    )

    project_path: StringProperty(
        name="Project Path",
        description="Folder where ZBrush and Blender exchange exported content",
        subtype="DIR_PATH",
        default=os.path.join(paths.PATH_GOZ, "GoZProjects", "Default/").replace(
            "\\", "/"
        ),
    )

    project_path_macos: StringProperty(
        name="macOS Project Path",
        description="Folder where ZBrush and Blender exchange files on macOS",
        subtype="DIR_PATH",
        default=MACOS_PROJECT_PATH,
    )
    project_path_windows: StringProperty(
        name="Windows Project Path",
        description="Folder where ZBrush and Blender exchange files on Windows",
        subtype="DIR_PATH",
        default=WINDOWS_PROJECT_PATH,
    )

    clean_project_path: BoolProperty(
        name="Clean Project Files",
        description="Clear temporary files in the project path before export to "
        "keep the GoZ bridge clean and save SSD space",
        default=False,
    )  # Default: False

    use_scale: EnumProperty(
        name="Scale",
        description="Choose how scale is converted between Blender and ZBrush",
        items=SCALE_ITEMS,
        default="BUNITS",
    )  # Default: BUNITS
    zbrush_scale: FloatProperty(
        name="ZBrush Scale",
        description="Target ZBrush scale",
        default=2.0,
        soft_min=0.01,
        min=0.000001,
        soft_max=10,
        step=0.01,
        precision=2,
        subtype="FACTOR",
    )
    manual_scale: FloatProperty(
        name="Scale Factor",
        description="Change the scale in ZBrush",
        default=1.0,
        soft_min=0.01,
        min=0.000001,
        soft_max=10,
        step=0.01,
        precision=2,
        subtype="FACTOR",
    )
    flip_x_axis: BoolProperty(
        name="Flip X Axis",
        description="Flip the X axis (before remapping)",
        default=False,
    )  # Default: False
    flip_y_axis: BoolProperty(
        name="Flip Y Axis",
        description="Flip the Y axis (before remapping)",
        default=False,
    )  # Default: False
    flip_z_axis: BoolProperty(
        name="Flip Z Axis",
        description="Flip the Z axis (before remapping)",
        default=False,
    )  # Default: False

    # Axis Remapping
    remap_x_axis: EnumProperty(
        name="Remap X Axis",
        description="Remap the X axis to another axis",
        items=REMAP_X_ITEMS,
        default="X",
        update=on_x_axis_remap_change
    )  # Default: X

    remap_y_axis: EnumProperty(
        name="Remap Y Axis",
        description="Remap the Y axis to another axis",
        items=REMAP_Y_ITEMS,
        default="Y",
        update=on_y_axis_remap_change
    )  # Default: Y

    remap_z_axis: EnumProperty(
        name="Remap Z Axis",
        description="Remap the Z axis to another axis",
        items=REMAP_Z_ITEMS,
        default="Z",
        update=on_z_axis_remap_change
    )  # Default: Z
    show_topbar_buttons: BoolProperty(
        name="Show Top Buttons",
        description="Show the export/import shortcut buttons in the Blender top bar",
        default=True,
    )  # Default: True
    show_button_text: BoolProperty(
        name="Show Top Button Text",
        description="Show text on the top bar Import/Export buttons",
        default=True,
    )  # Default: True
    flat_icons: BoolProperty(
        name="Use Flat Icons", description="Use flat icons without color", default=True
    )  # Default: True

    export_uv_flip_x: BoolProperty(
        name="UV Flip X", default=False
    )  # Default: False
    export_uv_flip_y: BoolProperty(name="UV Flip Y", default=True)  # Default: True

    """
    texture_format: EnumProperty(
        name="Image Format",
        description=" Output image format",
        items=[ ('TIFF', '.tif', ' Output image in TIFF format'),
                ('BMP', '.bmp', ' Output image in BMP format'),
                ('JPEG', '.jpg', ' Output image in JPEG format'),
                ('PNG', '.png', ' Output image in PNG format'),
               ],
        default='BMP')  # Default: BMP           """

    # EXPORT
    export_modifiers: EnumProperty(
        name="Modifiers",
        description="Modifier handling",
        items=EXPORT_MODIFIERS_ITEMS,
        default="ONLY_EXPORT",
    )  # Default: ONLY_EXPORT

    export_polygroups: EnumProperty(
        name="Polygroups",
        description="Create polygroups",
        items=EXPORT_POLYGROUPS_ITEMS,
        default="FACE_SETS",
    )  # Default: FACE_SETS

    export_weight_threshold: FloatProperty(
        name="Weight Threshold",
        description="Only vertex weights above the threshold are converted to polygroups",
        default=0.1,
        soft_min=0.01,
        min=0,
        max=1.0,
        step=0.01,
        precision=2,
        subtype="FACTOR",
    )

    export_mask: EnumProperty(
        name="Mask",
        description="Mask export mode",
        items=EXPORT_MASK_ITEMS,
        default="SCULPT_MASK",
    )

    export_remove_internal_faces: BoolProperty(
        name="Remove Internal Faces",
        description="Remove internal faces whose edges are used by more than 2 faces",
        default=True,
    )  # Default: True

    export_merge: BoolProperty(
        name="Merge Curve, Surface, Text and Meta Vertices",
        description="Merge vertices within the threshold in SURFACE, CURVE, FONT "
        "and META objects",
        default=False,
    )  # Default: False

    export_merge_distance: FloatProperty(
        name="Vertex Merge Threshold",
        description="Vertex merge threshold",
        default=0.0001,
        min=0,
        soft_min=0.0001,
        soft_max=0.01,
        step=0.0001,
        precision=4,
        subtype="DISTANCE",
    )

    export_run_zbrush: BoolProperty(
        name="Run ZBrush",
        description="Launch ZBrush after exporting from Blender",
        default=True,
    )  # Default:True

    # IMPORT
    import_timer: FloatProperty(
        name="Update Interval",
        description="Interval in seconds to check GoZ_ObjectList.txt for changes",
        default=0.5,
        min=0.1,
        soft_max=2.0,
        step=0.1,
        precision=2,
        subtype="FACTOR",
    )

    import_material: EnumProperty(
        name="Material",
        description="Material creation method",
        items=IMPORT_MATERIAL_ITEMS,
        default="POLYPAINT",
    )  # Default: POLYPAINT

    import_method: EnumProperty(
        name="Import Button Mode",
        description="Manual mode: press the import button after each send from ZBrush",
        items=IMPORT_METHOD_ITEMS,
        default="AUTOMATIC",
    )  # Default: AUTOMATIC

    import_mask: BoolProperty(
        name="Mask", description="Import the mask as a vertex group", default=True
    )  # Default: True

    import_uv: BoolProperty(
        name="UV Map", description="Import the UV map from ZBrush", default=True
    )  # Default: True
    import_uv_name: StringProperty(
        name="UV Map", description="Set the UV map name", default="UVMap"
    )  # Default: UVMap

    import_uv_flip_x: BoolProperty(
        name="UV Flip X", default=False
    )  # Default: False
    import_uv_flip_y: BoolProperty(name="UV Flip Y", default=True)  # Default: True

    import_subdiv: BoolProperty(
        name="Subdivision", description="Import subdivision levels", default=True
    )  # Default: True

    import_polypaint: BoolProperty(
        name="Polypaint", description="Import polypaint as vertex colors", default=True
    )  # Default: True
    import_polypaint_name: StringProperty(
        name="Vertex Color",
        description="Set the vertex color layer name",
        default="Col",
    )  # Default: Col

    import_polygroups: BoolProperty(
        name="Polygroups", description="Import polygroup data", default=True
    )  # Default: True
    import_polygroups_to_vertexgroups: BoolProperty(
        name="Polygroups to Vertex Groups",
        description="Import polygroups as vertex groups",
        default=False,
    )  # Default: False
    import_polygroups_to_facesets: BoolProperty(
        name="Polygroups to Face Sets",
        description="Import polygroups as face sets",
        default=True,
    )  # Default: True

    import_diffuse_suffix: StringProperty(
        name="Base Color", description="Set the base color texture suffix", default="_diff"
    )  # Default: _diff
    import_diffuse_colorspace: EnumProperty(
        name="",
        description="diffuse_colorspace",
        items=[
            (item.identifier, item.name, item.description)
            for item in bpy.types.ColorManagedInputColorspaceSettings.bl_rna.properties[
                "name"
            ].enum_items
        ],
        default="sRGB",
    )  # Default: sRGB

    import_displace_suffix: StringProperty(
        name="Displacement Map",
        description="Set the displacement map suffix",
        default="_disp",
    )  # Default: _disp

    import_displace_colorspace: EnumProperty(
        name="",
        description="displace_colorspace",
        items=[
            (item.identifier, item.name, item.description)
            for item in bpy.types.ColorManagedInputColorspaceSettings.bl_rna.properties[
                "name"
            ].enum_items
        ],
        default="Linear Rec.709",
    )  # Default: Linear

    import_normal_suffix: StringProperty(
        name="Normal Map", description="Set the normal map suffix", default="_norm"
    )  # Default: _norm

    import_normal_colorspace: EnumProperty(
        name="",
        description="normal_colorspace",
        items=[
            (item.identifier, item.name, item.description)
            for item in bpy.types.ColorManagedInputColorspaceSettings.bl_rna.properties[
                "name"
            ].enum_items
        ],
        default="Non-Color",
    )  # Default: Non-Color

    # DEBUG
    performance_profiling: BoolProperty(
        name="Debug: Profiling",
        description="Print timing info to the console. Slows down GoZ transfer when enabled!",
        default=False,
    )  # Default:False
    debug_output: BoolProperty(
        name="Debug: Output",
        description="Print debug info to the console. Slows down GoZ transfer when enabled!",
        default=False,
    )  # Default:False

    def draw_options(self, box):
        # GoB General Options
        box.use_property_split = True
        box.label(text=iface_("GoB General Options"), icon="PREFERENCES")
        col = box.column(align=False)

        utils.migrate_legacy_zbrush_exec(self)
        utils.migrate_legacy_project_path(self)
        if self.custom_pixologoc_path:
            utils.migrate_legacy_pixologic_path(self)

        paths_box = col.box()
        paths_box.label(text=iface_("System Paths"), icon="FILE_FOLDER")

        windows_box = paths_box.box()
        windows_header = windows_box.row(align=True)
        windows_header.use_property_split = False
        windows_header.prop(
            self,
            "show_windows_paths",
            text="",
            icon="TRIA_DOWN" if self.show_windows_paths else "TRIA_RIGHT",
            icon_only=True,
            emboss=False,
        )
        windows_header.label(text="Windows", translate=False)
        if self.show_windows_paths:
            windows_col = windows_box.column(align=True)
            windows_col.prop(
                self, "use_pixologic_path", text=iface_("Prefer Pixologic installation")
            )
            windows_col.prop(
                self, "zbrush_exec_windows", text=iface_("ZBrush Path"), translate=False
            )
            windows_col.prop(
                self, "project_path_windows", text=iface_("Project Path"), translate=False
            )
            if self.custom_pixologoc_path:
                windows_col.prop(
                    self,
                    "pixologoc_path_windows",
                    text=iface_("Pixologic Public Path"),
                    translate=False,
                )

        macos_box = paths_box.box()
        macos_header = macos_box.row(align=True)
        macos_header.use_property_split = False
        macos_header.prop(
            self,
            "show_macos_paths",
            text="",
            icon="TRIA_DOWN" if self.show_macos_paths else "TRIA_RIGHT",
            icon_only=True,
            emboss=False,
        )
        macos_header.label(text="macOS", translate=False)
        if self.show_macos_paths:
            macos_col = macos_box.column(align=True)
            macos_col.prop(
                self, "zbrush_exec_macos", text=iface_("ZBrush Path"), translate=False
            )
            macos_col.prop(
                self, "project_path_macos", text=iface_("Project Path"), translate=False
            )
            if self.custom_pixologoc_path:
                macos_col.prop(
                    self,
                    "pixologoc_path_macos",
                    text=iface_("Pixologic Public Path"),
                    translate=False,
                )

        paths_box.prop(self, "custom_pixologoc_path")
        paths_box.prop(self, "clean_project_path")

        col.separator()
        col.prop(self, "remap_x_axis")
        col.prop(self, "flip_x_axis")
        col.prop(self, "remap_y_axis")
        col.prop(self, "flip_y_axis")
        col.prop(self, "remap_z_axis")
        col.prop(self, "flip_z_axis")
        col.prop(self, "use_scale")
        if self.use_scale == "MANUAL":
            col.prop(self, "manual_scale")
        if self.use_scale == "ZUNITS":
            col.prop(self, "zbrush_scale")
        col.prop(self, "show_topbar_buttons")
        col.prop(self, "show_button_text")
        col.prop(self, "flat_icons")
        # col.prop(self, 'texture_format')

    def draw_import(self, box):
        # GoB Import Options
        box.use_property_split = True
        # box = layout.box()
        box.label(text=iface_("GoB Import Options"), icon="IMPORT")
        col = box.column(align=False)
        # box.prop(self, 'import_method') #TODO: disabled: some bugs when switching import method
        col.prop(self, "import_timer")
        col.prop(self, "import_material")
        col.prop(self, "import_mask")

        uv_row = col.row()
        uv_row.prop(self, "import_uv")
        if self.import_uv:
            uv_row.prop(self, "import_uv_name", text="")
            col.prop(self, "import_uv_flip_x")
            col.prop(self, "import_uv_flip_y")

        pp_row = col.row()
        pp_row.prop(self, "import_polypaint")
        if self.import_polypaint:
            pp_row.prop(self, "import_polypaint_name", text="")

        pg_col = col.column()
        pg_col.prop(self, "import_polygroups_to_vertexgroups")
        pg_col.prop(self, "import_polygroups_to_facesets")

        if self.import_material == "TEXTURES":
            row = box.row(align=True)
            row.prop(self, "import_diffuse_suffix")
            row.prop(self, "import_diffuse_colorspace")
            row = box.row(align=True)
            row.prop(self, "import_normal_suffix")
            row.prop(self, "import_normal_colorspace")
            row = box.row(align=True)
            row.prop(self, "import_displace_suffix")
            row.prop(self, "import_displace_colorspace")

    def draw_export(self, box):
        # GoB Export Options
        box.use_property_split = True
        box.label(text=iface_("GoB Export Options"), icon="EXPORT")
        col = box.column(align=False)
        col.prop(self, "export_modifiers")
        col.prop(self, "export_polygroups")
        if self.export_polygroups == "VERTEX_GROUPS":
            col.prop(self, "export_weight_threshold")
        col.prop(self, "export_mask")
        col.prop(self, "export_uv_flip_x")
        col.prop(self, "export_uv_flip_y")

        col.prop(self, "export_merge")
        if self.export_merge:
            col.prop(self, "export_merge_distance")
        col.prop(self, "export_remove_internal_faces")
        col.prop(self, "export_run_zbrush")

    def draw_debug(self, box):
        box.use_property_split = True
        col = box.column(align=True)
        col.prop(self, "performance_profiling")
        col.prop(self, "debug_output")

    def draw_help(self, box):
        # GoB Troubleshooting
        box.use_property_split = True
        # box = layout.box()
        box.label(text=iface_("GoB Troubleshooting"), icon="QUESTION")

        if platform.system() == "Windows":
            icons = ui.preview_collections["main"]
            box.operator(
                "gob.install_goz",
                text=iface_("Install GoZ"),
                icon_value=icons["GOZ_SEND"].icon_id,
            )

    def draw_author_box(self, layout):
        """底部的作者与仓库链接，全部指向 xieqsei 的 GoB_Speed 仓库。"""

        info_box = layout.box()
        info_box.label(
            text=f"{iface_('Author')}: {AUTHOR_NAMES}", icon="INFO"
        )
        link_row = info_box.row(align=True)
        link_row.operator(
            "wm.url_open", text="github.com/xieqsei/GoB_Speed", icon="URL"
        ).url = REPOSITORY_URL
        link_row.operator(
            "wm.url_open", text=iface_("Report Issue"), icon="URL"
        ).url = ISSUE_URL

    def draw(self, context):

        layout = self.layout
        # 版本标识：分支版显示为 “4.5.3-Speed”
        version_row = layout.row()
        version_row.alignment = "RIGHT"
        version_row.label(text=f"GoB {branch_version_string()}")
        # TAB BAR
        layout.use_property_split = False
        column = layout.column(align=True)
        row = column.row()
        row.prop(self, "tabs", expand=True)
        box = column.box()
        if self.tabs == "OPTIONS":
            self.draw_options(box)
        elif self.tabs == "EXPORT":
            self.draw_export(box)
        elif self.tabs == "IMPORT":
            self.draw_import(box)
        elif self.tabs == "HELP":
            self.draw_help(box)
        elif self.tabs == "DEBUG":
            self.draw_debug(box)

        self.draw_author_box(layout)
