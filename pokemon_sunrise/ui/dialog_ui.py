"""
对话框UI - 处理游戏中的文字对话
"""

import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_BLACK, COLOR_BG


class DialogUI:
    """对话框UI"""
    def __init__(self, screen):
        self.screen = screen
        self.font = None
        self.font_large = None
        self.small_font = None
        
        # 对话框位置
        self.box_height = 80
        self.box_y = SCREEN_HEIGHT - self.box_height - 10
        self.padding = 10
        
        # 文字
        self.lines = []
        self.current_line_index = 0
        self.char_index = 0
        self.char_speed = 3  # 每秒显示字符数
        self.last_update = 0
        
        # 是否等待确认
        self.waiting_for_input = False
        self.input_cooldown = 0
        
        # 回调函数
        self.on_complete = None
        
        self._init_fonts()
    
    def _init_fonts(self):
        """初始化字体"""
        try:
            self.font = pygame.font.Font(None, 20)
            self.font_large = pygame.font.Font(None, 24)
            self.small_font = pygame.font.Font(None, 16)
        except:
            self.font = pygame.font.SysFont('arial', 16)
            self.font_large = pygame.font.SysFont('arial', 20)
            self.small_font = pygame.font.SysFont('arial', 14)
    
    def show(self, text_lines, on_complete=None):
        """显示对话框"""
        if isinstance(text_lines, str):
            text_lines = [text_lines]
        self.lines = text_lines
        self.current_line_index = 0
        self.char_index = 0
        self.waiting_for_input = False
        self.input_cooldown = 0
        self.on_complete = on_complete
    
    def update(self, dt):
        """更新"""
        if self.input_cooldown > 0:
            self.input_cooldown -= dt
        
        if self.waiting_for_input:
            return
        
        # 自动显示文字
        if self.current_line_index < len(self.lines):
            current_line = self.lines[self.current_line_index]
            if self.char_index < len(current_line):
                self.char_index += self.char_speed * dt
                if self.char_index >= len(current_line):
                    self.char_index = len(current_line)
    
    def handle_input(self, event):
        """处理输入"""
        if event.type != pygame.KEYDOWN:
            return
        
        if self.input_cooldown > 0:
            return
        
        if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN or event.key == pygame.K_z:
            if self.waiting_for_input:
                # 下一行
                self.current_line_index += 1
                self.char_index = 0
                self.waiting_for_input = False
                
                if self.current_line_index >= len(self.lines):
                    # 完成
                    if self.on_complete:
                        self.on_complete()
                    return True
            else:
                # 立即显示完整行
                self.char_index = len(self.lines[self.current_line_index])
        
        return False
    
    def draw(self):
        """绘制"""
        if self.current_line_index >= len(self.lines):
            return
        
        # 绘制对话框背景
        box_rect = pygame.Rect(10, self.box_y, SCREEN_WIDTH - 20, self.box_height)
        pygame.draw.rect(self.screen, COLOR_WHITE, box_rect)
        pygame.draw.rect(self.screen, COLOR_BLACK, box_rect, 2)
        
        # 绘制当前行文字
        current_line = self.lines[self.current_line_index]
        display_text = current_line[:int(self.char_index)]
        
        # 换行处理
        words = display_text.split(' ')
        lines_to_draw = []
        current_draw_line = ""
        max_width = SCREEN_WIDTH - 40
        
        for word in words:
            test_line = current_draw_line + " " + word if current_draw_line else word
            if self.font.size(test_line)[0] < max_width:
                current_draw_line = test_line
            else:
                if current_draw_line:
                    lines_to_draw.append(current_draw_line)
                current_draw_line = word
        
        if current_draw_line:
            lines_to_draw.append(current_draw_line)
        
        y_offset = self.box_y + 15
        for line in lines_to_draw[:3]:  # 最多3行
            text_surface = self.font.render(line, True, COLOR_BLACK)
            self.screen.blit(text_surface, (20, y_offset))
            y_offset += 22
        
        # 绘制继续提示
        if self.char_index >= len(current_line) and not self.waiting_for_input:
            self.waiting_for_input = True
            self.input_cooldown = 0.2
        
        if self.waiting_for_input:
            prompt = self.font.render("▼", True, COLOR_BLACK)
            self.screen.blit(prompt, (SCREEN_WIDTH - 30, self.box_y + self.box_height - 20))
