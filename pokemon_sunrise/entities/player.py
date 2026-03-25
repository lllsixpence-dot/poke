"""
玩家类 - 管理玩家数据
"""

from entities.pokemon import Pokemon, create_starter_pokemon
from constants import Direction, MAP_FLOWER_VILLAGE


class Player:
    """玩家类"""
    def __init__(self, name="训练家"):
        self.name = name
        
        # 位置
        self.current_map = MAP_FLOWER_VILLAGE
        self.x = 8
        self.y = 11
        self.direction = Direction.DOWN
        
        # 组队（最多6只）
        self.party = []
        
        # 背包
        self.items = {
            'potion': 5,
            'super_potion': 2,
            'poke_ball': 10,
            'great_ball': 3,
        }
        
        # 图鉴（已遇到的宝可梦ID列表）
        self.pokedex_seen = set()
        self.pokedex_caught = set()
        
        # 徽章
        self.badges = []
        
        # 剧情进度
        self.story_flags = {
            'got_starter': False,
            'story_1': False,  # 第一次与劲敌战斗
            'story_2': False,  # 森林第二次战斗
            'story_3': False,  # 打败道馆
            'game_complete': False,
        }
        
        # 劲敌
        self.rival_name = "星河"
        
        # 游戏统计
        self.battles_won = 0
        self.battles_lost = 0
        self.play_time = 0  # 秒
    
    def add_pokemon(self, pokemon):
        """添加宝可梦到队伍"""
        if len(self.party) < 6:
            self.party.append(pokemon)
            return True
        return False
    
    def remove_pokemon(self, index):
        """移除宝可梦"""
        if 0 <= index < len(self.party):
            return self.party.pop(index)
        return None
    
    def get_first_non_fainted(self):
        """获取第一只非濒死宝可梦"""
        for pokemon in self.party:
            if not pokemon.is_fainted():
                return pokemon
        return None
    
    def heal_party(self):
        """回复整个队伍"""
        for pokemon in self.party:
            pokemon.heal()
    
    def has_fainted_party(self):
        """是否所有宝可梦都濒死"""
        return all(p.is_fainted() for p in self.party)
    
    def add_item(self, item_id, count=1):
        """添加道具"""
        if item_id in self.items:
            self.items[item_id] += count
        else:
            self.items[item_id] = count
    
    def remove_item(self, item_id, count=1):
        """移除道具"""
        if item_id in self.items and self.items[item_id] >= count:
            self.items[item_id] -= count
            if self.items[item_id] <= 0:
                del self.items[item_id]
            return True
        return False
    
    def has_item(self, item_id):
        """是否有道具"""
        return item_id in self.items and self.items[item_id] > 0
    
    def add_badge(self, badge_name):
        """添加徽章"""
        if badge_name not in self.badges:
            self.badges.append(badge_name)
    
    def has_badge(self, badge_name):
        """是否有徽章"""
        return badge_name in self.badges
    
    def set_flag(self, flag_name, value=True):
        """设置剧情标记"""
        self.story_flags[flag_name] = value
    
    def get_flag(self, flag_name):
        """获取剧情标记"""
        return self.story_flags.get(flag_name, False)
    
    def see_pokemon(self, species_id):
        """看到宝可梦（加入图鉴）"""
        self.pokedex_seen.add(species_id)
    
    def catch_pokemon(self, pokemon):
        """捕捉宝可梦"""
        self.pokedex_caught.add(pokemon.species_id)
        pokemon.is_player_owned = True
        return self.add_pokemon(pokemon)
    
    def get_total_level(self):
        """获取队伍总等级"""
        return sum(p.level for p in self.party)
    
    def __repr__(self):
        return f"Player {self.name} at {self.current_map} ({self.x}, {self.y})"
