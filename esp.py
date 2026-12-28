import sys
import pyMeow as pm
from offsets import *

try:
    proc = pm.open_process("ac_client.exe")
    base = pm.get_module(proc, "ac_client.exe")["base"]
except Exception as e:
    sys.exit(e)

WIDTH = 1920
HEIGHT = 1080
CROSSHAIR_GAP = 6
CROSSHAIR_SIZE = 12
CROSSHAIR_THICKNESS = 1.5
CROSSHAIR_COLOR = pm.get_color("green")


class Colors:
    cyan = pm.get_color("cyan")
    orange = pm.get_color("orange")
    white = pm.get_color("white")
    black = pm.get_color("black")
    green = pm.get_color("green")
    red = pm.get_color("red")


class Entity:
    def __init__(self, addr):
        self.addr = addr
        self.health = pm.r_int(proc, addr + health)
        if self.health <= 0:
            raise Exception("Entity is not alive.")
        self.name = pm.r_string(proc, addr + name)
        self.armor = pm.r_int(proc, addr + armor)
        self.team = pm.r_int(proc, addr + team)
        self.color = Colors.cyan if self.team else Colors.orange
        self.pos3d = pm.r_vec3(proc, self.addr + pos)
        self.fpos3d = pm.r_vec3(proc, self.addr + fpos)
        self.pos2d = self.fpos2d = None
        self.head = self.width = self.center = None

    def wts(self, vm):
        try:
            self.pos2d = pm.world_to_screen(vm, self.pos3d)
            self.fpos2d = pm.world_to_screen(vm, self.fpos3d)
            self.head = self.fpos2d["y"] - self.pos2d["y"]
            self.width = self.head / 2
            self.center = self.width / 2
            return True
        except:
            return False

    def draw_box(self):
        pm.draw_rectangle(
            posX=self.pos2d["x"] - self.center,
            posY=self.pos2d["y"] - self.center / 2,
            width=self.width,
            height=self.head + self.center / 2,
            color=pm.fade_color(self.color, 0.3),
        )
        pm.draw_rectangle_lines(
            posX=self.pos2d["x"] - self.center,
            posY=self.pos2d["y"] - self.center / 2,
            width=self.width,
            height=self.head + self.center / 2,
            color=self.color,
            lineThick=1.2,
        )

    def draw_name(self):
        textSize = pm.measure_text(self.name, 15) / 2
        pm.draw_text(
            text=self.name,
            posX=self.pos2d["x"] - textSize,
            posY=self.pos2d["y"],
            fontSize=15,
            color=Colors.white,
        )

    def draw_health_bar(self):
        clamped_hp = max(0, min(100, self.health))
        bar_width = 4
        box_x = self.pos2d["x"] - self.center
        box_y = self.pos2d["y"] - self.center / 2
        box_h = self.head + self.center / 2
        bar_x = box_x - bar_width - 3
        fill_h = box_h * (clamped_hp / 100.0)
        hp_color = Colors.green if clamped_hp > 50 else (Colors.orange if clamped_hp > 25 else Colors.red)

        pm.draw_rectangle(
            posX=bar_x - 1,
            posY=box_y - 1,
            width=bar_width + 2,
            height=box_h + 2,
            color=Colors.black,
        )
        pm.draw_rectangle(
            posX=bar_x,
            posY=box_y + (box_h - fill_h),
            width=bar_width,
            height=fill_h,
            color=hp_color,
        )


def get_local_team():
    try:
        local_addr = pm.r_int(proc, base + esp_local_player)
        if local_addr:
            return pm.r_int(proc, local_addr + team)
    except:
        pass
    return None


def get_crosshair_center():
    try:
        win = pm.get_window_info("AssaultCube")
        return win["width"] / 2, win["height"] / 2
    except Exception:
        return WIDTH / 2, HEIGHT / 2


def draw_crosshair():
    cx, cy = get_crosshair_center()
    pm.draw_line(
        cx - CROSSHAIR_GAP - CROSSHAIR_SIZE,
        cy,
        cx - CROSSHAIR_GAP,
        cy,
        CROSSHAIR_COLOR,
        CROSSHAIR_THICKNESS,
    )
    pm.draw_line(
        cx + CROSSHAIR_GAP,
        cy,
        cx + CROSSHAIR_GAP + CROSSHAIR_SIZE,
        cy,
        CROSSHAIR_COLOR,
        CROSSHAIR_THICKNESS,
    )
    pm.draw_line(
        cx,
        cy - CROSSHAIR_GAP - CROSSHAIR_SIZE,
        cx,
        cy - CROSSHAIR_GAP,
        CROSSHAIR_COLOR,
        CROSSHAIR_THICKNESS,
    )
    pm.draw_line(
        cx,
        cy + CROSSHAIR_GAP,
        cx,
        cy + CROSSHAIR_GAP + CROSSHAIR_SIZE,
        CROSSHAIR_COLOR,
        CROSSHAIR_THICKNESS,
    )
    pm.draw_circle(cx, cy, 1.5, CROSSHAIR_COLOR)


def run_esp(enabled=True, box=True, name_esp=True, health_bar=True, team_check=True):
    if not enabled:
        return
    p_count = pm.r_int(proc, base + player_count)
    local_team = get_local_team() if team_check else None
    if p_count > 1:
        ent_buffer = pm.r_ints(
            proc, pm.r_int(proc, base + entity_list), p_count
        )[1:]
        v_matrix = pm.r_floats(proc, base + view_matrix, 16)
        for addr in ent_buffer:
            try:
                ent = Entity(addr)
                if team_check and local_team is not None and ent.team == local_team:
                    continue
                if ent.wts(v_matrix):
                    if box:
                        ent.draw_box()
                    if name_esp:
                        ent.draw_name()
                    if health_bar:
                        ent.draw_health_bar()
            except:
                continue