"""
游戏主类 - 整合所有系统 (完整版)
"""

import pygame
import random
import time
import os
import json

from constants import (SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, SCALE, FPS,
                      COLOR_BLACK, COLOR_WHITE, COLOR_BG, COLOR_GRAY, COLOR_GREEN,
                      COLOR_RED, COLOR_YELLOW, COLOR_DARK_GRAY,
                      GameState, Direction, Type, Status)
from entities.player import Player
from entities.pokemon import Pokemon, create_starter_pokemon, Move
from systems.battle_system import Battle
from ui.dialog_ui import DialogUI
from ui.battle_ui import BattleUI
from data.map_data import get_map_data, is_walkable, is_grass, has_event, MAPS


class Game:
    """游戏主类"""
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("宝可梦：晨曦地区")
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.state = GameState.TITLE
        self.previous_state = None
        
        # 玩家
        self.player = Player()
        
        # 地图系统
        self.current_map_data = None
        self._load_map(self.player.current_map)
        
        # 对话系统
        self.dialog = DialogUI(self.screen)
        self.dialog_callback = None
        
        # 战斗系统
        self.battle = None
        self.battle_ui = BattleUI(self.screen)
        self.selected_move = 0
        
        # 世界模式输入
        self.move_timer = 0
        self.move_delay = 0.15
        
        # 菜单
        self.menu_index = 0
        self.sub_menu = None
        
        # NPC交互
        self.talking_to_npc = None
        self.npc_dialog_index = 0
        
        # 商店
        self.shop_items = [
            ('精灵球', 'poke_ball', 200),
            ('超级球', 'great_ball', 600),
            ('伤药', 'potion', 300),
            ('好伤药', 'super_potion', 700),
        ]
        
        # 战斗消息
        self.battle_messages = []
        self.enemy_turn_pending = False
        
        # 初始化
        self._init_assets()
        
        # 尝试加载存档
        self._try_load_game()
    
    def _init_assets(self):
        """初始化资源"""
        self._create_player_sprite()
        self._create_tile_sprites()
    
    def _create_player_sprite(self):
        """创建玩家精灵"""
        size = TILE_SIZE
        self.player_sprite = pygame.Surface((size, size))
        self.player_sprite.fill(COLOR_GREEN)
        pygame.draw.rect(self.player_sprite, COLOR_WHITE, (4, 2, 8, 8))
        pygame.draw.rect(self.player_sprite, COLOR_WHITE, (4, 10, 8, 6))
    
    def _create_tile_sprites(self):
        """创建瓦片精灵"""
        self.tiles = {}
        
        # 墙
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill(COLOR_GRAY)
        pygame.draw.rect(tile, (100, 100, 100), (0, 0, TILE_SIZE, TILE_SIZE), 1)
        self.tiles[0] = tile
        
        # 草
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((100, 180, 100))
        self.tiles[1] = tile
        
        # 水
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((50, 150, 255))
        pygame.draw.rect(tile, (30, 130, 235), (2, 2, 12, 12))
        self.tiles[2] = tile
        
        # 路
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((200, 180, 150))
        self.tiles[3] = tile
        
        # 门
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((150, 100, 50))
        pygame.draw.rect(tile, (100, 70, 30), (2, 0, 12, 16))
        self.tiles[4] = tile
        
        # 告示牌
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((180, 160, 130))
        pygame.draw.rect(tile, (100, 80, 50), (4, 10, 8, 6))
        self.tiles[5] = tile
        
        # 高草（遇敌）
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((80, 160, 80))
        pygame.draw.line(tile, (60, 140, 60), (4, 12), (4, 4))
        pygame.draw.line(tile, (60, 140, 60), (8, 12), (8, 2))
        pygame.draw.line(tile, (60, 140, 60), (12, 12), (12, 4))
        self.tiles[6] = tile
        
        # 树
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((80, 120, 80))
        pygame.draw.circle(tile, (60, 100, 60), (8, 8), 6)
        pygame.draw.rect(tile, (100, 60, 40), (6, 12, 4, 4))
        self.tiles[7] = tile
        
        # 房子
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((200, 150, 100))
        pygame.draw.polygon(tile, (180, 80, 80), [(2, 14), (8, 4), (14, 14)])
        self.tiles[8] = tile
        
        # 地板
        tile = pygame.Surface((TILE_SIZE, TILE_SIZE))
        tile.fill((220, 200, 180))
        self.tiles[9] = tile
    
    def _load_map(self, map_id):
        """加载地图"""
        self.current_map_data = get_map_data(map_id)
        if self.current_map_data:
            self.player.current_map = map_id
    
    def _try_load_game(self):
        """尝试加载存档"""
        save_path = "saves/save_slot1.json"
        if os.path.exists(save_path):
            try:
                with open(save_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                self._restore_game_state(data)
                return True
            except:
                pass
        return False
    
    def _restore_game_state(self, data):
        """恢复游戏状态"""
        player_data = data.get('player', {})
        self.player.name = player_data.get('name', '训练家')
        self.player.current_map = player_data.get('current_map', 'flower_village')
        self.player.x = player_data.get('x', 8)
        self.player.y = player_data.get('y', 11)
        self._load_map(self.player.current_map)
        
        # 恢复队伍
        self.player.party = []
        for pdata in player_data.get('party', []):
            p = Pokemon(pdata.get('species_id', 1), pdata.get('level', 5))
            p.current_hp = pdata.get('current_hp', p.max_hp)
            p.exp = pdata.get('exp', p.level ** 3)
            self.player.party.append(p)
        
        # 恢复背包
        self.player.items = player_data.get('items', {})
        
        # 恢复徽章
        self.player.badges = player_data.get('badges', [])
        
        # 恢复剧情标记
        self.player.story_flags = player_data.get('story_flags', {})
        
        self.state = GameState.WORLD
    
    def run(self):
        """主循环"""
        running = True
        last_time = time.time()
        
        while running:
            dt = time.time() - last_time
            last_time = time.time()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.USEREVENT + 1:
                    # 敌人回合
                    self._execute_enemy_turn()
                else:
                    self._handle_event(event)
            
            self._update(dt)
            self._render()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
    
    def _handle_event(self, event):
        """处理事件"""
        if self.state == GameState.TITLE:
            self._handle_title_event(event)
        elif self.state == GameState.WORLD:
            self._handle_world_event(event)
        elif self.state == GameState.DIALOG:
            self._handle_dialog_event(event)
        elif self.state == GameState.MENU:
            self._handle_menu_event(event)
        elif self.state == GameState.BATTLE:
            self._handle_battle_event(event)
        elif self.state == GameState.SHOP:
            self._handle_shop_event(event)
        elif self.state == GameState.ENDING:
            self._handle_ending_event(event)
    
    def _update(self, dt):
        """更新"""
        if self.state == GameState.WORLD:
            self._update_world(dt)
        elif self.state == GameState.DIALOG:
            self.dialog.update(dt)
    
    def _render(self):
        """渲染"""
        self.screen.fill(COLOR_BG)
        
        if self.state == GameState.TITLE:
            self._render_title()
        elif self.state == GameState.WORLD:
            self._render_world()
        elif self.state == GameState.DIALOG:
            self._render_world()
            self.dialog.draw()
        elif self.state == GameState.MENU:
            self._render_world()
            self._render_menu()
        elif self.state == GameState.BATTLE:
            self._render_battle()
        elif self.state == GameState.SHOP:
            self._render_world()
            self._render_shop()
        elif self.state == GameState.ENDING:
            self._render_ending()
    
    # ===== 标题画面 =====
    def _handle_title_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self._show_intro()
    
    def _render_title(self):
        """渲染标题画面"""
        self.screen.fill((50, 100, 150))
        
        font_large = pygame.font.Font(None, 40)
        title = font_large.render("宝可梦：晨曦地区", True, COLOR_WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)
        
        font = pygame.font.Font(None, 24)
        subtitle = font.render("Pokemon: Sunrise Region", True, COLOR_WHITE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 120))
        self.screen.blit(subtitle, subtitle_rect)
        
        start = font.render("按 ENTER 开始游戏", True, (255, 255, 100))
        start_rect = start.get_rect(center=(SCREEN_WIDTH // 2, 250))
        self.screen.blit(start, start_rect)
        
        copyright = pygame.font.Font(None, 16).render("2026 Pokemon Fan Game", True, COLOR_WHITE)
        self.screen.blit(copyright, (SCREEN_WIDTH // 2 - 80, 300))
    
    # ===== 剧情开始 =====
    def _show_intro(self):
        """显示开场剧情"""
        self.state = GameState.DIALOG
        self.dialog.show([
            "晨曦地区——这是一片被晨光眷顾的土地...",
            "今天，你即将踏上成为宝可梦大师的旅程！",
            "首先，去找花芽博士领取你的第一只宝可梦吧！",
        ], on_complete=self._show_starter_choice)
    
    def _show_starter_choice(self):
        """显示初始宝可梦选择"""
        self.state = GameState.MENU
        self.sub_menu = 'starter_choice'
        self.dialog.show([
            "晨曦博士：欢迎欢迎！我是晨曦博士！",
            "在晨曦地区，每个训练家都会获得一只宝可梦作为伙伴！",
            "现在，请从这三只宝可梦中选择你的伙伴！",
        ], on_complete=self._show_starter_options_callback)
    
    def _show_starter_options_callback(self):
        """显示初始宝可梦选项（回调）"""
        self.state = GameState.MENU
        self.sub_menu = 'starter_choice_input'
        self.dialog.show([
            "1 - 叶芽兽 (草属性)",
            "2 - 焰仔兽 (火属性)",
            "3 - 水滴兽 (水属性)",
            "",
            "按数字键 1、2 或 3 选择",
        ])
    
    def _handle_starter_choice(self, choice):
        """选择初始宝可梦"""
        starter = create_starter_pokemon(choice)
        self.player.add_pokemon(starter)
        self.player.set_flag('got_starter')
        self.player.see_pokemon(starter.species_id)
        
        type_name = Type.to_string(starter.type1)
        self.dialog.show([
            f"你选择了 {starter.name}！",
            f"{starter.name}是一只可爱的{type_name}属性宝可梦！",
            f"好好照顾它，和它一起成长吧！",
        ], on_complete=self._show_rival_intro)
    
    def _show_rival_intro(self):
        """显示劲敌介绍"""
        self.state = GameState.WORLD
        
        # 找到劲敌NPC并对话
        for npc in self.current_map_data.get('npcs', []):
            if npc.get('id') == 'rival_intro':
                self._talk_to_npc(npc)
                return
        
        # 如果没找到劲敌，直接开始战斗教程
        self._show_battle_tutorial()
    
    def _show_battle_tutorial(self):
        """显示战斗教程"""
        self.dialog.show([
            "在晨曦地区，你可能会遇到野生的宝可梦！",
            "按 1-4 选择招式与它们战斗！",
            "按 5 使用精灵球捕捉宝可梦！",
            "按 6 使用伤药恢复HP！",
            "现在，去领取你的宝可梦图鉴吧！",
        ])
    
    # ===== 世界模式 =====
    def _update_world(self, dt):
        """更新世界模式"""
        if self.move_timer > 0:
            self.move_timer -= dt
        
        if self.move_timer <= 0 and self.state == GameState.WORLD:
            keys = pygame.key.get_pressed()
            
            dx, dy = 0, 0
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy = -1
                self.player.direction = Direction.UP
            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy = 1
                self.player.direction = Direction.DOWN
            elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -1
                self.player.direction = Direction.LEFT
            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = 1
                self.player.direction = Direction.RIGHT
            
            if dx != 0 or dy != 0:
                self._try_move(dx, dy)
                self.move_timer = self.move_delay
    
    def _handle_world_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self._open_menu()
            elif event.key == pygame.K_z or event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                self._try_interact()
    
    def _try_move(self, dx, dy):
        """尝试移动"""
        new_x = self.player.x + dx
        new_y = self.player.y + dy
        
        if is_walkable(self.player.current_map, new_x, new_y):
            self.player.x = new_x
            self.player.y = new_y
            
            # 检查传送点
            event_data = has_event(self.player.current_map, new_x, new_y)
            if event_data and event_data[0] == 'warp':
                warp = event_data[1]
                self._load_map(warp['target_map'])
                self.player.x = warp['target_x']
                self.player.y = warp['target_y']
            
            # 检查遇敌（高草）
            if is_grass(self.player.current_map, new_x, new_y):
                if random.random() < 0.12:
                    self._trigger_random_battle()
    
    def _try_interact(self):
        """尝试与NPC或事件交互"""
        x, y = self.player.x, self.player.y
        
        if self.player.direction == Direction.UP:
            y -= 1
        elif self.player.direction == Direction.DOWN:
            y += 1
        elif self.player.direction == Direction.LEFT:
            x -= 1
        elif self.player.direction == Direction.RIGHT:
            x += 1
        
        event_data = has_event(self.player.current_map, x, y)
        
        if event_data:
            if event_data[0] == 'npc':
                self._talk_to_npc(event_data[1])
            elif event_data[0] == 'warp':
                warp = event_data[1]
                self._load_map(warp['target_map'])
                self.player.x = warp['target_x']
                self.player.y = warp['target_y']
            elif event_data[0] == 'heal':
                self._trigger_heal()
            elif event_data[0] == 'shop':
                self._open_shop()
    
    def _trigger_heal(self):
        """触发回复"""
        self.state = GameState.DIALOG
        self.player.heal_party()
        self.dialog.show([
            "欢迎来到宝可梦中心！",
            "我们已为你的宝可梦恢复HP！",
            "祝你在晨曦地区旅途愉快！",
        ])
    
    def _open_shop(self):
        """打开商店"""
        self.state = GameState.SHOP
    
    def _talk_to_npc(self, npc):
        """与NPC对话"""
        self.talking_to_npc = npc
        self.npc_dialog_index = 0
        self.state = GameState.DIALOG
        
        # 触发剧情
        if 'trigger' in npc and not self.player.get_flag(npc['trigger']):
            self._trigger_npc_event(npc)
        else:
            self.dialog.show(npc['dialog'], on_complete=self._on_npc_dialog_complete)
    
    def _on_npc_dialog_complete(self):
        """NPC对话完成"""
        self.state = GameState.WORLD
        self.talking_to_npc = None
    
    def _trigger_npc_event(self, npc):
        """触发NPC事件"""
        trigger = npc.get('trigger')
        
        if trigger == 'story_1':
            self.dialog.show(npc['dialog'], on_complete=self._start_rival_battle_1)
            self.player.set_flag('story_1')
        elif trigger == 'story_2':
            self.dialog.show(npc['dialog'], on_complete=self._start_rival_battle_2)
            self.player.set_flag('story_2')
        elif trigger == 'gym_battle':
            self.dialog.show(npc['dialog'], on_complete=self._start_gym_battle)
    
    def _start_gym_battle(self):
        """开始道馆战斗"""
        # 道馆馆主的宝可梦
        leader_pokemon = [
            Pokemon(3, level=12, is_player_owned=False),  # 水滴兽
            Pokemon(3, level=12, is_player_owned=False),  # 水滴兽
            Pokemon(9, level=14, is_player_owned=False),  # 水甲兽
        ]
        
        self.battle = Battle(self.player.party, leader_pokemon, battle_type='gym', trainer='流水')
        self.state = GameState.BATTLE
        self.battle_messages = ["道馆馆主流水开始了挑战！", f"上吧！{self.player.party[0].name}！"]
    
    def _start_rival_battle_1(self):
        """劲敌战斗1"""
        rival_species = {1: 2, 2: 3, 3: 1}
        player_species = self.player.party[0].species_id
        rival_pokemon = Pokemon(rival_species[player_species], level=8, is_player_owned=False)
        
        self.battle = Battle(self.player.party, [rival_pokemon], battle_type='trainer', trainer='星河')
        self.state = GameState.BATTLE
        self.battle_messages = ["劲敌星河想要战斗！", f"上吧！{self.player.party[0].name}！"]
    
    def _start_rival_battle_2(self):
        """劲敌战斗2"""
        rival_species = {1: 2, 2: 3, 3: 1}
        player_species = self.player.party[0].species_id
        rival1 = Pokemon(rival_species[player_species], level=18, is_player_owned=False)
        rival2 = Pokemon(5, level=16, is_player_owned=False)
        
        self.battle = Battle(self.player.party, [rival1, rival2], battle_type='trainer', trainer='星河')
        self.state = GameState.BATTLE
        self.battle_messages = ["劲敌星河出现了！", "这次我不会输！"]
    
    def _trigger_random_battle(self):
        """触发随机战斗"""
        map_name = self.player.current_map
        
        if map_name == 'morning_forest':
            wild_species = [1, 4, 5, 22, 25]
            wild = Pokemon(random.choice(wild_species), level=random.randint(5, 12), is_player_owned=False)
        elif map_name == 'flower_village':
            wild_species = [1, 4]
            wild = Pokemon(random.choice(wild_species), level=3, is_player_owned=False)
        else:
            wild_species = [1, 4, 23]
            wild = Pokemon(random.randint(1, 4), level=random.randint(3, 8), is_player_owned=False)
        
        self.battle = Battle(self.player.party, [wild], battle_type='wild')
        self.state = GameState.BATTLE
        self.battle_messages = [f"野生的{self.battle.enemy_pokemon.name}出现了！"]
    
    def _open_menu(self):
        """打开菜单"""
        self.state = GameState.MENU
        self.sub_menu = 'main'
        self.menu_index = 0
    
    # ===== 渲染世界 =====
    def _render_world(self):
        """渲染世界"""
        if not self.current_map_data:
            return
        
        tiles = self.current_map_data['tiles']
        map_height = len(tiles)
        map_width = len(tiles[0]) if map_height > 0 else 0
        
        offset_x = SCREEN_WIDTH // 2 - self.player.x * TILE_SIZE
        offset_y = SCREEN_HEIGHT // 2 - self.player.y * TILE_SIZE
        
        for y in range(map_height):
            for x in range(map_width):
                tile_id = tiles[y][x]
                if tile_id in self.tiles:
                    self.screen.blit(self.tiles[tile_id], 
                                   (x * TILE_SIZE + offset_x, y * TILE_SIZE + offset_y))
        
        # 绘制NPC
        for npc in self.current_map_data.get('npcs', []):
            npc_x = npc['x'] * TILE_SIZE + offset_x
            npc_y = npc['y'] * TILE_SIZE + offset_y
            pygame.draw.rect(self.screen, (255, 200, 100), (npc_x + 2, npc_y + 2, 12, 12))
        
        # 绘制玩家
        player_screen_x = self.player.x * TILE_SIZE + offset_x
        player_screen_y = self.player.y * TILE_SIZE + offset_y
        self.screen.blit(self.player_sprite, (player_screen_x, player_screen_y))
        
        # 绘制地图名称
        font = pygame.font.Font(None, 20)
        name = font.render(self.current_map_data['name'], True, COLOR_WHITE)
        self.screen.blit(name, (5, 5))
        
        # 绘制帮助提示
        help_text = font.render("Z/空格:对话/确认  ESC:菜单", True, (200, 200, 200))
        self.screen.blit(help_text, (5, SCREEN_HEIGHT - 20))
    
    # ===== 对话事件 =====
    def _handle_dialog_event(self, event):
        if event.type == pygame.KEYDOWN:
            if self.dialog.handle_input(event):
                if self.talking_to_npc:
                    self.state = GameState.WORLD
                    self.talking_to_npc = None
                elif self.sub_menu == 'starter_choice_input':
                    self._show_starter_options_callback()
    
    # ===== 菜单 =====
    def _handle_menu_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state = GameState.WORLD
                self.sub_menu = None
            elif event.key == pygame.K_UP or event.key == pygame.K_w:
                self.menu_index = (self.menu_index - 1) % 4
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.menu_index = (self.menu_index + 1) % 4
            elif event.key == pygame.K_z or event.key == pygame.K_RETURN:
                self._select_menu_option()
            elif event.key == pygame.K_1:
                if self.sub_menu == 'starter_choice_input':
                    self._handle_starter_choice(1)
            elif event.key == pygame.K_2:
                if self.sub_menu == 'starter_choice_input':
                    self._handle_starter_choice(2)
            elif event.key == pygame.K_3:
                if self.sub_menu == 'starter_choice_input':
                    self._handle_starter_choice(3)
    
    def _select_menu_option(self):
        """选择菜单选项"""
        if self.sub_menu == 'main':
            if self.menu_index == 0:
                self._show_party()
            elif self.menu_index == 1:
                self._show_bag()
            elif self.menu_index == 2:
                self._save_game()
            elif self.menu_index == 3:
                self.state = GameState.WORLD
                self.sub_menu = None
    
    def _show_party(self):
        """显示队伍"""
        party_info = [f"Lv.{p.level} {p.name} HP:{p.current_hp}/{p.max_hp}" for p in self.player.party]
        if not party_info:
            party_info = ["队伍是空的"]
        self.dialog.show(party_info)
        self.sub_menu = 'party'
    
    def _show_bag(self):
        """显示背包"""
        item_names = {'poke_ball': '精灵球', 'great_ball': '超级球', 
                     'potion': '伤药', 'super_potion': '好伤药'}
        items = [f"{item_names.get(k, k)}: {v}" for k, v in self.player.items.items()]
        if not items:
            items = ["背包是空的"]
        self.dialog.show(items)
        self.sub_menu = 'bag'
    
    def _save_game(self):
        """保存游戏"""
        os.makedirs("saves", exist_ok=True)
        save_data = {
            "player": {
                "name": self.player.name,
                "current_map": self.player.current_map,
                "x": self.player.x,
                "y": self.player.y,
                "party": [
                    {"species_id": p.species_id, "level": p.level, 
                     "current_hp": p.current_hp, "exp": p.exp}
                    for p in self.player.party
                ],
                "items": self.player.items,
                "badges": self.player.badges,
                "story_flags": self.player.story_flags,
            },
            "timestamp": time.time(),
            "version": "1.0"
        }
        
        try:
            with open("saves/save_slot1.json", 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
            self.dialog.show(["游戏已保存！"], on_complete=self._on_save_complete)
        except:
            self.dialog.show(["保存失败！"])
    
    def _on_save_complete(self):
        """保存完成回调"""
        self.state = GameState.WORLD
        self.sub_menu = None
    
    def _render_menu(self):
        """渲染菜单"""
        if self.sub_menu == 'main':
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill((0, 0, 0))
            self.screen.blit(overlay, (0, 0))
            
            menu_width, menu_height = 150, 120
            menu_x = (SCREEN_WIDTH - menu_width) // 2
            menu_y = (SCREEN_HEIGHT - menu_height) // 2
            
            pygame.draw.rect(self.screen, COLOR_WHITE, (menu_x, menu_y, menu_width, menu_height))
            pygame.draw.rect(self.screen, COLOR_BLACK, (menu_x, menu_y, menu_width, menu_height), 2)
            
            font = pygame.font.Font(None, 20)
            options = ["宝可梦", "背包", "存档", "返回游戏"]
            
            for i, option in enumerate(options):
                color = COLOR_RED if i == self.menu_index else COLOR_BLACK
                text = font.render(f"> {option}" if i == self.menu_index else f"  {option}", True, color)
                self.screen.blit(text, (menu_x + 10, menu_y + 15 + i * 25))
    
    # ===== 战斗 =====
    def _handle_battle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.battle and self.battle.battle_type == 'wild':
                    self.state = GameState.WORLD
                    self.battle = None
                    self.battle_messages = []
            elif event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                if self.battle and self.battle.is_player_turn and not self.battle.is_over:
                    move_idx = event.key - pygame.K_1
                    if move_idx < len(self.battle.player_pokemon.moves):
                        self.selected_move = move_idx
                        messages = self.battle.execute_player_move(move_idx)
                        self.battle_messages.extend(messages)
                        
                        if not self.battle.is_over:
                            self.enemy_turn_pending = True
                            pygame.time.set_timer(pygame.USEREVENT + 1, 800, 1)
            elif event.key == pygame.K_5:
                if self.battle and self.battle.battle_type == 'wild' and self.player.has_item('poke_ball'):
                    self.player.remove_item('poke_ball')
                    catch_result = self.battle.attempt_catch('poke_ball')
                    self.battle_messages.extend(catch_result)
                    if '捉到了' in catch_result[0]:
                        caught = self.battle.enemy_pokemon
                        self.player.catch_pokemon(caught)
                        self.player.see_pokemon(caught.species_id)
                        self.battle = None
                        self.state = GameState.WORLD
                        self.battle_messages = []
            elif event.key == pygame.K_6:
                if self.battle and self.player.has_item('potion'):
                    self.player.remove_item('potion')
                    heal_msgs = self.battle.use_item('potion', 0)
                    self.battle_messages.extend(heal_msgs)
    
    def _execute_enemy_turn(self):
        """执行敌人回合"""
        if self.battle and self.enemy_turn_pending and not self.battle.is_over:
            self.enemy_turn_pending = False
            messages = self.battle.execute_enemy_turn()
            self.battle_messages.extend(messages)
    
    def _render_battle(self):
        """渲染战斗"""
        if self.battle:
            self.battle_ui.draw(self.battle)
            
            # 绘制战斗消息
            font = pygame.font.Font(None, 18)
            y = 170
            for msg in self.battle_messages[-4:]:
                text = font.render(msg[:50], True, COLOR_BLACK)
                self.screen.blit(text, (20, y))
                y += 18
            
            # 绘制提示
            font_small = pygame.font.Font(None, 14)
            y = SCREEN_HEIGHT - 50
            hints = []
            if self.battle.is_player_turn and not self.battle.is_over:
                hints = ["1-4:招式 5:球 6:药 ESC:逃跑"]
            elif not self.battle.is_player_turn and not self.battle.is_over:
                hints = ["..."]
            elif self.battle.is_over:
                hints = ["按任意键继续..."]
            
            for hint in hints:
                text = font_small.render(hint, True, COLOR_DARK_GRAY)
                self.screen.blit(text, (280, y))
            
            # 绘制选择光标
            if self.battle.is_player_turn and not self.battle.is_over:
                self.battle_ui.draw_selection_cursor(self.battle, self.selected_move)
            
            # 战斗结束
            if self.battle.is_over:
                self._handle_battle_end()
    
    def _handle_battle_end(self):
        """处理战斗结束"""
        if self.battle.player_won:
            self.player.battles_won += 1
            
            if self.battle.battle_type == 'gym':
                self._handle_gym_victory()
            elif self.battle.trainer == '星河':
                self._handle_rival_victory()
            else:
                self.dialog.show([
                    "战斗胜利！",
                    "获得了一定量经验值！",
                ], on_complete=self._on_battle_dialog_complete)
        else:
            self.player.battles_lost += 1
            self.dialog.show([
                "所有宝可梦都濒死了...",
                "被送到了宝可梦中心...",
            ], on_complete=self._on_battle_fainted_complete)
        
        self.battle = None
        self.battle_messages = []
    
    def _on_battle_dialog_complete(self):
        """战斗对话完成"""
        self.state = GameState.WORLD
    
    def _on_battle_fainted_complete(self):
        """濒死对话完成"""
        self.player.heal_party()
        self.state = GameState.WORLD
    
    def _handle_gym_victory(self):
        """处理道馆胜利"""
        self.player.add_badge('流水徽章')
        self.player.set_flag('story_gym_beaten')
        self.dialog.show([
            "馆主流水：输得心服口服...",
            "你和宝可梦的羁绊真的很强！",
            "这是流水徽章，是你打败道馆的证明！",
            "继续前进吧，未来的宝可梦冠军！",
        ], on_complete=self._show_ending)
    
    def _handle_rival_victory(self):
        """处理劲敌战斗胜利"""
        if not self.player.get_flag('story_2'):
            self.dialog.show([
                "星河：哼！这次只是运气好！",
                "下次我一定会赢你的！",
            ], on_complete=self._on_battle_dialog_complete)
        else:
            self.dialog.show([
                "星河：可恶...又输了！",
                "你变强了啊...下次一定会赢你！",
                "我会比你先成为冠军的！",
            ], on_complete=self._on_battle_dialog_complete)
    
    # ===== 商店 =====
    def _handle_shop_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state = GameState.WORLD
            elif event.key == pygame.K_1:
                self._buy_item(0)
            elif event.key == pygame.K_2:
                self._buy_item(1)
            elif event.key == pygame.K_3:
                self._buy_item(2)
            elif event.key == pygame.K_4:
                self._buy_item(3)
    
    def _buy_item(self, index):
        """购买道具"""
        if 0 <= index < len(self.shop_items):
            name, item_id, price = self.shop_items[index]
            self.player.add_item(item_id, 1)
            self.dialog.show([f"购买了 1个 {name}！"], on_complete=self._on_shop_buy_complete)
    
    def _on_shop_buy_complete(self):
        """购买完成"""
        self.state = GameState.SHOP
    
    def _render_shop(self):
        """渲染商店"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(220)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        font = pygame.font.Font(None, 20)
        
        pygame.draw.rect(self.screen, COLOR_WHITE, (40, 40, SCREEN_WIDTH - 80, SCREEN_HEIGHT - 80))
        pygame.draw.rect(self.screen, COLOR_BLACK, (40, 40, SCREEN_WIDTH - 80, SCREEN_HEIGHT - 80), 2)
        
        title = font.render("银杏市商店", True, COLOR_BLACK)
        self.screen.blit(title, (50, 50))
        
        for i, (name, item_id, price) in enumerate(self.shop_items):
            count = self.player.items.get(item_id, 0)
            text = font.render(f"{i+1}. {name} - ${price} (持有: {count})", True, COLOR_BLACK)
            self.screen.blit(text, (50, 90 + i * 30))
        
        hint = font.render("按1-4购买, ESC返回", True, COLOR_DARK_GRAY)
        self.screen.blit(hint, (50, SCREEN_HEIGHT - 80))
    
    # ===== 结局 =====
    def _show_ending(self):
        """显示结局"""
        self.state = GameState.ENDING
    
    def _handle_ending_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.__init__()
    
    def _render_ending(self):
        """渲染结局"""
        self.screen.fill((30, 30, 80))
        
        font_large = pygame.font.Font(None, 36)
        font = pygame.font.Font(None, 22)
        
        title = font_large.render("恭喜你完成了第一章！", True, COLOR_WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 60))
        self.screen.blit(title, title_rect)
        
        subtitle = font.render("~ 晨曦的约定 ~", True, (255, 255, 150))
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(subtitle, subtitle_rect)
        
        lines = [
            f"训练家: {self.player.name}",
            f"获得的徽章: {', '.join(self.player.badges) if self.player.badges else '无'}",
            f"打败的训练家: {self.player.battles_won}",
            f"捕捉的宝可梦: {len(self.player.pokedex_caught)}",
            f"队伍等级: Lv.{self.player.party[0].level if self.player.party else 0}",
            "",
            "感谢游玩《宝可梦：晨曦地区》！",
            "这只是冒险的开始...",
            "未来还有更多的地区等待你去探索！",
            "",
            "按 ENTER 重新开始",
        ]
        
        y = 140
        for line in lines:
            text = font.render(line, True, COLOR_WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
            self.screen.blit(text, text_rect)
            y += 28


# 启动游戏
if __name__ == '__main__':
    game = Game()
    game.run()
