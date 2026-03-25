"""
战斗系统 - 处理回合制战斗逻辑
"""

import random
from constants import Type, Status, MoveCategory, get_type_effectiveness
from entities.pokemon import Move


class BattleResult:
    """战斗结果"""
    def __init__(self, player_won=False, exp_gained=0, items_gained=None, message=""):
        self.player_won = player_won
        self.exp_gained = exp_gained
        self.items_gained = items_gained or []
        self.message = message


class Battle:
    """战斗类"""
    def __init__(self, player_party, enemy_party, battle_type='wild', trainer=None):
        self.player_party = player_party  # 玩家队伍
        self.enemy_party = enemy_party    # 敌方队伍
        
        self.player_pokemon = None
        self.enemy_pokemon = None
        
        self.battle_type = battle_type  # 'wild', 'trainer', 'gym'
        self.trainer = trainer  # 训练家信息
        
        self.turn = 0
        self.is_player_turn = True
        self.is_over = False
        self.player_won = False
        
        self.messages = []
        self.current_message = ""
        
        # 选择第一只宝可梦
        self.player_pokemon = self._select_next_pokemon(player_party)
        self.enemy_pokemon = self._select_next_pokemon(enemy_party)
        
        # 初始消息
        if battle_type == 'wild':
            self.messages.append(f"野生的{self.enemy_pokemon.name}出现了！")
        elif battle_type == 'trainer' and trainer:
            self.messages.append(f"{trainer}想要战斗！")
        elif battle_type == 'gym' and trainer:
            self.messages.append(f"道馆馆主{trainer}开始了挑战！")
        
        self.messages.append(f"上吧！{self.player_pokemon.name}！")
    
    def _select_next_pokemon(self, party):
        """选择下一只可用的宝可梦"""
        for pokemon in party:
            if not pokemon.is_fainted():
                return pokemon
        return None
    
    def get_current_state(self):
        """获取当前战斗状态"""
        return {
            'player_pokemon': self.player_pokemon,
            'enemy_pokemon': self.enemy_pokemon,
            'is_player_turn': self.is_player_turn,
            'messages': self.messages,
            'is_over': self.is_over,
            'player_won': self.player_won,
        }
    
    def execute_player_move(self, move_index):
        """执行玩家招式"""
        if self.is_over or not self.is_player_turn:
            return []
        
        self.messages = []
        
        # 检查是否有可用的招式
        if move_index >= len(self.player_pokemon.moves):
            self.messages.append("无法使用这个招式！")
            return self.messages
        
        move = self.player_pokemon.moves[move_index]
        
        # 检查PP
        if move.pp <= 0:
            self.messages.append(f"{move.name}的PP用完了！")
            return self.messages
        
        # 消耗PP
        move.pp -= 1
        
        # 检查异常状态
        if self.player_pokemon.status == Status.ASLEEP:
            if self.player_pokemon.status_turns > 0:
                self.player_pokemon.status_turns -= 1
                self.messages.append(f"{self.player_pokemon.name}正在睡觉！")
                self.is_player_turn = False
                return self.messages
            else:
                self.player_pokemon.status = Status.NONE
                self.messages.append(f"{self.player_pokemon.name}醒来了！")
        
        if self.player_pokemon.status == Status.FROZEN:
            if random.random() < 0.2:
                self.messages.append(f"{self.player_pokemon.name}解冻了！")
                self.player_pokemon.status = Status.NONE
            else:
                self.messages.append(f"{self.player_pokemon.name}被冻住了！")
                self.is_player_turn = False
                return self.messages
        
        if self.player_pokemon.status == Status.PARALYZED:
            if random.random() < 0.25:
                self.messages.append(f"{self.player_pokemon.name}因为麻痹无法行动！")
                self.is_player_turn = False
                return self.messages
        
        # 执行招式
        result = self._execute_move(self.player_pokemon, self.enemy_pokemon, move)
        self.messages.extend(result)
        
        # 检查是否击败敌人
        if self.enemy_pokemon.is_fainted():
            self._handle_enemy_fainted()
        else:
            self.is_player_turn = False
        
        return self.messages
    
    def execute_enemy_turn(self):
        """执行敌人回合"""
        if self.is_over:
            return []
        
        self.messages = []
        
        # 敌人自动选择招式（随机选择一个）
        if not self.enemy_pokemon or self.enemy_pokemon.is_fainted():
            self._handle_enemy_fainted()
            return self.messages
        
        # 检查异常状态
        if self.enemy_pokemon.status == Status.ASLEEP:
            if self.enemy_pokemon.status_turns > 0:
                self.enemy_pokemon.status_turns -= 1
                self.messages.append(f"{self.enemy_pokemon.name}正在睡觉！")
            else:
                self.enemy_pokemon.status = Status.NONE
                self.messages.append(f"{self.enemy_pokemon.name}醒来了！")
        
        if self.enemy_pokemon.status == Status.FROZEN:
            if random.random() < 0.2:
                self.messages.append(f"{self.enemy_pokemon.name}解冻了！")
                self.enemy_pokemon.status = Status.NONE
            else:
                self.messages.append(f"{self.enemy_pokemon.name}被冻住了！")
                self.is_player_turn = True
                return self.messages
        
        # 随机选择招式
        available_moves = [m for m in self.enemy_pokemon.moves if m.pp > 0]
        if not available_moves:
            self.messages.append(f"{self.enemy_pokemon.name}没有可用的招式了！")
        else:
            move = random.choice(available_moves)
            move.pp -= 1
            
            result = self._execute_move(self.enemy_pokemon, self.player_pokemon, move)
            self.messages.extend(result)
        
        # 检查是否击败玩家宝可梦
        if self.player_pokemon.is_fainted():
            self._handle_player_pokemon_fainted()
        else:
            self.is_player_turn = True
        
        return self.messages
    
    def _execute_move(self, attacker, defender, move):
        """执行招式"""
        messages = []
        
        messages.append(f"{attacker.name}使用了{move.name}！")
        
        # 变化技
        if move.category == MoveCategory.STATUS:
            messages.append("但是没有效果！")
            return messages
        
        # 检查命中率
        hit_roll = random.randint(1, 100)
        if hit_roll > move.accuracy:
            messages.append("攻击没有命中！")
            return messages
        
        # 计算伤害
        damage = self._calculate_damage(attacker, defender, move)
        
        # 造成伤害
        is_critical = self._check_critical()
        if is_critical:
            damage = int(damage * 1.5)
            messages.append("击中要害！")
        
        defender.take_damage(damage)
        messages.append(f"造成了{damage}点伤害！")
        
        # 属性克制
        types = defender.get_types()
        effectiveness = get_type_effectiveness(move.type, types)
        if effectiveness > 1:
            messages.append("效果拔群！")
        elif effectiveness < 1:
            messages.append("效果不好...")
        
        # 状态异常（简化：固定概率）
        if move.type == Type.FIRE and random.random() < 0.1:
            if defender.status == Status.NONE:
                defender.status = Status.BURNED
                messages.append(f"{defender.name}陷入了灼伤状态！")
        elif move.type == Type.WATER and random.random() < 0.1:
            if defender.status == Status.NONE:
                defender.status = Status.PARALYZED
                defender.speed = int(defender.speed * 0.75)
                messages.append(f"{defender.name}陷入了麻痹状态！")
        
        # 睡眠（简化）
        if move.name in ['幻象光', '催眠术'] and random.random() < 0.3:
            if defender.status == Status.NONE:
                defender.status = Status.ASLEEP
                defender.status_turns = random.randint(2, 4)
                messages.append(f"{defender.name}睡着了！")
        
        return messages
    
    def _calculate_damage(self, attacker, defender, move):
        """计算伤害"""
        level = attacker.level
        power = move.power
        
        if move.category == MoveCategory.PHYSICAL:
            attack = attacker.attack
            defense = defender.defense
        else:
            attack = attacker.sp_attack
            defense = defender.sp_defense
        
        # 经典伤害公式
        damage = ((2 * level / 5 + 2) * power * attack / defense) / 50 + 2
        
        # STAB加成
        if move.type in attacker.get_types():
            damage *= 1.5
        
        # 属性克制
        effectiveness = get_type_effectiveness(move.type, defender.get_types())
        damage *= effectiveness
        
        # 随机数
        damage *= random.uniform(0.85, 1.0)
        
        return max(1, int(damage))
    
    def _check_critical(self):
        """检查是否击中要害"""
        # 1/16 的概率
        return random.random() < 0.0625
    
    def _handle_enemy_fainted(self):
        """处理敌人濒死"""
        exp_gain = self._calculate_exp()
        self.messages.append(f"{self.enemy_pokemon.name}濒死了！")
        self.messages.append(f"获得了{exp_gain}点经验值！")
        
        # 经验值分配
        results = self.player_pokemon.gain_exp(exp_gain)
        for r in results:
            self.messages.append(r)
        
        # 检查进化
        if self.player_pokemon.can_evolve():
            evo_result = self.player_pokemon.evolve()
            if evo_result:
                self.messages.append(evo_result)
        
        # 检查是否还有敌人
        next_enemy = self._select_next_pokemon(self.enemy_party)
        if next_enemy:
            self.enemy_pokemon = next_enemy
            self.messages.append(f"野生{self.enemy_pokemon.name}出现了！")
        else:
            self.is_over = True
            self.player_won = True
            self.messages.append("战斗胜利！")
    
    def _handle_player_pokemon_fainted(self):
        """处理玩家宝可梦濒死"""
        self.messages.append(f"{self.player_pokemon.name}濒死了！")
        
        # 检查是否还有可用的宝可梦
        next_pokemon = self._select_next_pokemon(self.player_party)
        if next_pokemon:
            self.player_pokemon = next_pokemon
            self.messages.append(f"去吧！{self.player_pokemon.name}！")
        else:
            self.is_over = True
            self.player_won = False
            self.messages.append("所有宝可梦都濒死了...")
            self.messages.append("被送到了宝可梦中心...")
    
    def _calculate_exp(self):
        """计算经验值"""
        # 简化：敌方等级 * 10
        return self.enemy_pokemon.level * 10
    
    def attempt_catch(self, ball_type='poke_ball'):
        """尝试捕捉"""
        if self.battle_type != 'wild':
            return ["无法捕捉训练家的宝可梦！"]
        
        if not self.enemy_pokemon:
            return ["没有可捕捉的宝可梦！"]
        
        # 捕捉率计算（简化）
        max_hp = self.enemy_pokemon.max_hp
        current_hp = self.enemy_pokemon.current_hp
        hp_factor = (max_hp - current_hp) / max_hp
        
        # 球系数
        ball_factor = {'poke_ball': 1.0, 'great_ball': 1.5, 'ultra_ball': 2.0}.get(ball_type, 1.0)
        
        catch_rate = 30 * hp_factor * ball_factor
        roll = random.random() * 100
        
        if roll < catch_rate:
            return [f"捉到了{self.enemy_pokemon.name}！"]
        else:
            return [f"{self.enemy_pokemon.name}挣脱了！"]
    
    def use_item(self, item_id, target_index=0):
        """使用道具"""
        messages = []
        
        if item_id == 'potion':
            pokemon = self.player_party[target_index]
            heal_amount = min(50, pokemon.max_hp - pokemon.current_hp)
            pokemon.current_hp += heal_amount
            messages.append(f"{pokemon.name}恢复了{heal_amount}点HP！")
        elif item_id == 'super_potion':
            pokemon = self.player_party[target_index]
            heal_amount = min(200, pokemon.max_hp - pokemon.current_hp)
            pokemon.current_hp += heal_amount
            messages.append(f"{pokemon.name}恢复了{heal_amount}点HP！")
        
        return messages
