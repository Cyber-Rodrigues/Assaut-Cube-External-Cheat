import pyMeow as pm
from offsets import *
class Cheats:
    def __init__(self):
        self.proc = pm.open_process("ac_client.exe")
        self.base_module = pm.get_module(self.proc, "ac_client.exe")["base"]
        self.base_addr = self.base_module + local_player
        self.god_mod = pm.pointer_chain_32(self.proc, self.base_addr, heath_offset)
        self.fov = self.base_module + fov_player
        self.rapid_fire = pm.pointer_chain_32(self.proc, self.base_addr,[0x164])
        self.infinite_ammo = pm.pointer_chain_32(self.proc,self.base_addr,ammo_offset)
        self.fly_hack = pm.pointer_chain_32(self.proc,self.base_addr,fly_offset)
    def update_god_mode(self, enabled: bool, target_health: int = 100):
        # Só atua quando estiver explicitamente ativado no menu
        if not enabled:
            return
        try:
            pm.w_int(self.proc, self.god_mod, target_health)
        except Exception as e:
            print(f"[Erro God Mode] {e}")
    def fov_changer(self,fov_to_change:float):
        pm.w_float(self.proc,self.fov,fov_to_change)
    def update_rapid_fire(self, enabled: bool,value=0):
        # Só atua quando estiver explicitamente ativado no menu
        if not enabled:
            return
        try:
            pm.w_float(self.proc, self.rapid_fire, value)
        except Exception as e:
            print(f"{e}")
    def update_infinite_ammo(self,enabled:bool):
        if not enabled:
            return
        try:
            
            pm.w_int(self.proc, self.infinite_ammo,AMMO)
        except Exception as e:
            print(f"{e}")
    def update_fly_hack(self,enabled:bool):
        if not enabled:
            return
        try:
        
            pm.w_int(self.proc, self.fly_hack,FLY)
        except NameError as e:
            print(e)

