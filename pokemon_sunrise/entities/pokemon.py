"""
宝可梦类 - 代表一只宝可梦实例
"""

import random
from constants import Type, Status, MoveCategory, get_type_effectiveness
from data.pokemon_data import POKEMON_SPECIES, MOVES, learn_moves_for_level


class Move:
    """招式类"""
    def __init__(self, move_id):
        data = MOVES.get(move_id)
        if data:
            self.move_id = move_id
            self.name = data[0]
            self.type = data[1]
            self.category = data[2]
            self.power = data[3]
            self.accuracy = data[4]
            self.pp = data[5]
            self.max_pp = data[5]
            self.description = data[6]
        else:
            self.move_id = 0
            self.name = '撞击'
            self.type = Type.NORMAL
            self.category = MoveCategory.PHYSICAL
            self.power = 40
            self.accuracy = 100
            self.pp = 35
            self.max_pp = 35
            self.description = '撞击对手'
    
    def __repr__(self):
        return f"{self.name}({Type.to_string(self.type)}, P:{self.power})"


class Pokemon:
    """宝可梦类"""
    def __init__(self, species_id, level=5, is_player_owned=True):
        self.species_id = species_id
        self.is_player_owned = is_player_owned
        
        # 获取基础数据
        data = POKEMON_SPECIES.get(species_id, POKEMON_SPECIES[1])
        
        self.name = data['name']
        self.level = level
        
        # 属性
        self.type1 = data['type1']
        self.type2 = data['type2']
        
        # 种族值
        self.base_hp = data['base_hp']
        self.base_attack = data['base_attack']
        self.base_defense = data['base_defense']
        self.base_sp_attack = data['base_sp_attack']
        self.base_sp_defense = data['base_sp_defense']
        self.base_speed = data['base_speed']
        
        # 计算能力值（简化版：直接用种族值 + 等级修正）
        self.max_hp = self.calculate_stat(self.base_hp)
        self.current_hp = self.max_hp
        self.attack = self.calculate_stat(self.base_attack)
        self.defense = self.calculate_stat(self.base_defense)
        self.sp_attack = self.calculate_stat(self.base_sp_attack)
        self.sp_defense = self.calculate_stat(self.base_sp_defense)
        self.speed = self.calculate_stat(self.base_speed)
        
        # 经验值
        self.exp = self.calculate_exp_for_level(level)
        self.exp_to_next = self.calculate_exp_for_level(level + 1)
        
        # 特性
        self.ability = data['ability']
        
        # 状态
        self.status = Status.NONE
        self.status_turns = 0
        
        # 招式
        self.moves = []
        self.learn_moves()
        
        # 进化信息
        self.evolve_to = data.get('evolve_to')
        self.evolve_level = data.get('evolve_level')
    
    def calculate_stat(self, base):
        """计算能力值"""
        return int(base + (base * self.level / 50)) + 5
    
    def calculate_exp_for_level(self, level):
        """计算升到指定等级所需的总经验值（使用经典的三次方公式）"""
        return level ** 3
    
    def get_exp_to_next_level(self):
        """获取升级所需经验值"""
        return self.exp_to_next - self.exp
    
    def gain_exp(self, amount):
        """获得经验值"""
        self.exp += amount
        messages = []
        
        # 检查升级
        while self.exp >= self.exp_to_next:
            if self.level < 100:
                self.level_up()
                messages.append(f"{self.name}升到了{self.level}级！")
            else:
                self.exp = self.exp_to_next
                break
        
        return messages
    
    def level_up(self):
        """升级"""
        if self.level >= 100:
            return
        
        self.level += 1
        self.exp_to_next = self.calculate_exp_for_level(self.level + 1)
        
        # 能力值提升
        old_max_hp = self.max_hp
        self.max_hp = self.calculate_stat(self.base_hp)
        self.current_hp += (self.max_hp - old_max_hp)
        
        self.attack = self.calculate_stat(self.base_attack)
        self.defense = self.calculate_stat(self.base_defense)
        self.sp_attack = self.calculate_stat(self.base_sp_attack)
        self.sp_defense = self.calculate_stat(self.base_sp_defense)
        self.speed = self.calculate_stat(self.base_speed)
        
        # 检查是否学会新招式
        new_moves = learn_moves_for_level(self.species_id, self.level)
        for move_id in new_moves:
            if not self.has_move(move_id) and len(self.moves) < 4:
                self.moves.append(Move(move_id))
                return f"学会了新招式！"
        
        return None
    
    def learn_moves(self):
        """学习初始招式"""
        level_moves = learn_moves_for_level(self.species_id, self.level)
        for move_id in level_moves:
            if len(self.moves) < 4:
                self.moves.append(Move(move_id))
    
    def has_move(self, move_id):
        """是否已学会该招式"""
        return any(m.move_id == move_id for m in self.moves)
    
    def can_evolve(self):
        """是否可以进化"""
        if not self.evolve_to:
            return False
        if self.evolve_level and self.level >= self.evolve_level:
            return True
        return False
    
    def evolve(self):
        """进化"""
        if not self.evolve_to:
            return None
        
        new_species = self.evolve_to
        new_data = POKEMON_SPECIES.get(new_species)
        if not new_data:
            return None
        
        old_name = self.name
        self.species_id = new_species
        self.name = new_data['name']
        self.type1 = new_data['type1']
        self.type2 = new_data['type2']
        
        # 更新种族值
        self.base_hp = new_data['base_hp']
        self.base_attack = new_data['base_attack']
        self.base_defense = new_data['base_defense']
        self.base_sp_attack = new_data['base_sp_attack']
        self.base_sp_defense = new_data['base_sp_defense']
        self.base_speed = new_data['base_speed']
        
        # 重新计算能力值
        hp_ratio = self.current_hp / self.max_hp if self.max_hp > 0 else 1
        self.max_hp = self.calculate_stat(self.base_hp)
        self.current_hp = int(self.max_hp * hp_ratio)
        
        self.attack = self.calculate_stat(self.base_attack)
        self.defense = self.calculate_stat(self.base_defense)
        self.sp_attack = self.calculate_stat(self.base_sp_attack)
        self.sp_defense = self.calculate_stat(self.base_sp_defense)
        self.speed = self.calculate_stat(self.base_speed)
        
        # 更新进化信息
        self.evolve_to = new_data.get('evolve_to')
        self.evolve_level = new_data.get('evolve_level')
        
        # 进化后可能学会新招式
        new_level_moves = learn_moves_for_level(self.species_id, self.level)
        for move_id in new_level_moves:
            if not self.has_move(move_id) and len(self.moves) < 4:
                self.moves.append(Move(move_id))
        
        return f"{old_name}进化成了{self.name}！"
    
    def heal(self):
        """完全回复"""
        self.current_hp = self.max_hp
        self.status = Status.NONE
        self.status_turns = 0
        for move in self.moves:
            move.pp = move.max_pp
    
    def heal_half(self):
        """回复一半HP"""
        self.current_hp = min(self.max_hp, self.current_hp + self.max_hp // 2)
    
    def take_damage(self, damage):
        """受到伤害"""
        self.current_hp = max(0, self.current_hp - damage)
        return self.current_hp <= 0
    
    def apply_burn_damage(self):
        """应用灼伤伤害"""
        if self.status == Status.BURNED:
            return self.max_hp // 8
        return 0
    
    def apply_poison_damage(self):
        """应用中毒伤害"""
        if self.status == Status.POISONED:
            return self.max_hp // 8
        return 0
    
    def is_fainted(self):
        """是否濒死"""
        return self.current_hp <= 0
    
    def get_types(self):
        """获取属性列表"""
        if self.type2 == Type.NONE:
            return [self.type1]
        return [self.type1, self.type2]
    
    def __repr__(self):
        return f"{self.name} Lv.{self.level} HP:{self.current_hp}/{self.max_hp}"


def create_pokemon_by_id(species_id, level=5):
    """通过ID创建宝可梦"""
    return Pokemon(species_id, level)


def create_starter_pokemon(choice):
    """创建初始宝可梦"""
    # 1=叶芽兽(草), 2=焰仔兽(火), 3=水滴兽(水)
    starters = {1: 1, 2: 2, 3: 3}
    species_id = starters.get(choice, 1)
    return Pokemon(species_id, level=5, is_player_owned=True)
