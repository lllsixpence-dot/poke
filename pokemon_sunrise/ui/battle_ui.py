"""
战斗UI - 显示战斗界面
"""

import pygame
from constants import (SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_BLACK, 
                       COLOR_RED, COLOR_GREEN, COLOR_YELLOW, COLOR_GRAY,
                       COLOR_HP_GREEN, COLOR_HP_YELLOW, COLOR_HP_RED, Type)


class BattleUI:
    """战斗UI"""
    def __init__(self, screen):
        self.screen = screen
        self.font = None
        self.font_large = None
        self.small_font = None
        self._init_fonts()
    
    def _init_fonts(self):
        """初始化字体"""
        try:
            self.font = pygame.font.Font(None, 18)
            self.font_large = pygame.font.Font(None, 20)
            self.small_font = pygame.font.Font(None, 14)
        except:
            self.font = pygame.font.SysFont('arial', 14)
            self.font_large = pygame.font.SysFont('arial', 16)
            self.small_font = pygame.font.SysFont('arial', 12)
    
    def draw(self, battle):
        """绘制战斗界面"""
        if not battle.player_pokemon or not battle.enemy_pokemon:
            return
        
        # 绘制背景
        self._draw_background()
        
        # 绘制敌方信息
        self._draw_enemy_info(battle.enemy_pokemon)
        
        # 绘制玩家信息
        self._draw_player_info(battle.player_pokemon)
        
        # 绘制战斗信息
        self._draw_battle_messages(battle.messages[-3:])
        
        # 绘制菜单（如果需要）
        if battle.is_player_turn and not battle.is_over:
            self._draw_battle_menu(battle.player_pokemon)
    
    def _draw_background(self):
        """绘制战斗背景"""
        # 简化版本：渐变背景
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(200 - ratio * 100)
            g = int(220 - ratio * 100)
            b = int(255 - ratio * 50)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (0, y))
        
        # 地面
        pygame.draw.rect(self.screen, (180, 180, 150), (0, 200, SCREEN_WIDTH, 120))
    
    def _draw_hp_bar(self, x, y, current, max_hp, width=100):
        """绘制HP条"""
        ratio = current / max_hp if max_hp > 0 else 0
        
        # 背景
        pygame.draw.rect(self.screen, COLOR_GRAY, (x, y, width, 10))
        
        # 血条颜色
        if ratio > 0.5:
            color = COLOR_HP_GREEN
        elif ratio > 0.2:
            color = COLOR_HP_YELLOW
        else:
            color = COLOR_HP_RED
        
        # 血条
        pygame.draw.rect(self.screen, color, (x, y, int(width * ratio), 10))
        
        # 边框
        pygame.draw.rect(self.screen, COLOR_BLACK, (x, y, width, 10), 1)
    
    def _draw_type_badge(self, x, y, type_id):
        """绘制属性标签"""
        colors = {
            1: (180, 180, 180),   # NORMAL
            2: (255, 100, 50),    # FIRE
            3: (50, 150, 255),    # WATER
            4: (50, 200, 50),     # GRASS
            5: (255, 220, 50),    # ELECTRIC
            6: (150, 150, 255),   # FLYING
            7: (200, 100, 50),    # FIGHTING
            8: (255, 100, 200),   # PSYCHIC
            9: (100, 50, 100),    # DARK
        }
        color = colors.get(type_id, (128, 128, 128))
        type_name = Type.to_string(type_id)
        
        # 背景
        pygame.draw.rect(self.screen, color, (x, y, 35, 16))
        pygame.draw.rect(self.screen, COLOR_BLACK, (x, y, 35, 16), 1)
        
        # 文字
        text = self.small_font.render(type_name[:2], True, COLOR_WHITE)
        text_rect = text.get_rect(center=(x + 17, y + 8))
        self.screen.blit(text, text_rect)
    
    def _draw_enemy_info(self, pokemon):
        """绘制敌方信息"""
        # 位置
        x, y = 20, 30
        
        # 名称和等级
        name_text = self.font_large.render(f"Lv.{pokemon.level} {pokemon.name}", True, COLOR_BLACK)
        self.screen.blit(name_text, (x, y))
        
        # HP标签
        hp_label = self.small_font.render("HP", True, COLOR_BLACK)
        self.screen.blit(hp_label, (x, y + 25))
        
        # HP条
        self._draw_hp_bar(x + 20, y + 26, pokemon.current_hp, pokemon.max_hp, 80)
        
        # HP数值
        hp_text = self.small_font.render(f"{pokemon.current_hp}/{pokemon.max_hp}", True, COLOR_BLACK)
        self.screen.blit(hp_text, (x + 105, y + 25))
        
        # 状态
        if pokemon.status != 0:
            status_text = self.small_font.render(f"[{Type.to_string(pokemon.status)}]", True, COLOR_RED)
            self.screen.blit(status_text, (x + 60, y + 25))
        
        # 属性
        self._draw_type_badge(x + 130, y, pokemon.type1)
        if pokemon.type2 != Type.NONE:
            self._draw_type_badge(x + 130, y + 18, pokemon.type2)
    
    def _draw_player_info(self, pokemon):
        """绘制玩家信息"""
        # 位置
        x, y = 220, 130
        
        # 名称和等级
        name_text = self.font_large.render(f"Lv.{pokemon.level} {pokemon.name}", True, COLOR_BLACK)
        self.screen.blit(name_text, (x, y))
        
        # HP标签
        hp_label = self.small_font.render("HP", True, COLOR_BLACK)
        self.screen.blit(hp_label, (x, y + 25))
        
        # HP条
        self._draw_hp_bar(x + 20, y + 26, pokemon.current_hp, pokemon.max_hp, 120)
        
        # HP数值
        hp_text = self.small_font.render(f"{pokemon.current_hp}/{pokemon.max_hp}", True, COLOR_BLACK)
        self.screen.blit(hp_text, (x + 145, y + 25))
        
        # 状态
        if pokemon.status != 0:
            status_text = self.small_font.render(f"[{Type.to_string(pokemon.status)}]", True, COLOR_RED)
            self.screen.blit(status_text, (x + 80, y + 25))
        
        # 属性
        self._draw_type_badge(x + 180, y, pokemon.type1)
        if pokemon.type2 != Type.NONE:
            self._draw_type_badge(x + 180, y + 18, pokemon.type2)
        
        # EXP条（可选）
        exp_ratio = 1 - (pokemon.exp_to_next - pokemon.exp) / (pokemon.exp_to_next - (pokemon.exp - (pokemon.level ** 3)) + 1) if pokemon.exp > 0 else 0
        exp_ratio = max(0, min(1, exp_ratio))
        pygame.draw.rect(self.screen, COLOR_YELLOW, (x, y + 42, 120, 6))
        pygame.draw.rect(self.screen, COLOR_BLACK, (x, y + 42, 120, 6), 1)
    
    def _draw_battle_messages(self, messages):
        """绘制战斗消息"""
        if not messages:
            return
        
        y = 220
        
        for msg in messages[-3:]:
            text = self.font.render(msg[:40], True, COLOR_BLACK)
            self.screen.blit(text, (20, y))
            y += 18
    
    def _draw_battle_menu(self, pokemon):
        """绘制战斗菜单"""
        menu_x = 20
        menu_y = 250
        
        # 绘制4个招式选项
        for i, move in enumerate(pokemon.moves[:4]):
            # 背景
            pygame.draw.rect(self.screen, COLOR_WHITE, (menu_x + i * 110, menu_y, 105, 50))
            pygame.draw.rect(self.screen, COLOR_BLACK, (menu_x + i * 110, menu_y, 105, 50), 1)
            
            # 招式名
            name_text = self.small_font.render(move.name, True, COLOR_BLACK)
            self.screen.blit(name_text, (menu_x + i * 110 + 5, menu_y + 5))
            
            # 属性颜色
            type_color = Type.to_color(move.type)
            pygame.draw.rect(self.screen, type_color, (menu_x + i * 110 + 5, menu_y + 20, 20, 12))
            
            # PP
            pp_text = self.small_font.render(f"PP {move.pp}/{move.max_pp}", True, COLOR_GRAY)
            self.screen.blit(pp_text, (menu_x + i * 110 + 30, menu_y + 20))
            
            # 威力
            if move.power > 0:
                power_text = self.small_font.render(f"威力{move.power}", True, COLOR_BLACK)
                self.screen.blit(power_text, (menu_x + i * 110 + 5, menu_y + 35))
            else:
                power_text = self.small_font.render("变化", True, COLOR_GRAY)
                self.screen.blit(power_text, (menu_x + i * 110 + 5, menu_y + 35))
    
    def draw_selection_cursor(self, battle, selected_index):
        """绘制选择光标"""
        if selected_index < 4:
            menu_x = 20
            menu_y = 250
            x = menu_x + selected_index * 110 + 100
            y = menu_y + 45
            pygame.draw.polygon(self.screen, COLOR_RED, [(x, y), (x - 8, y - 6), (x - 8, y + 6)])
