"""
宝可梦：晨曦地区 - 常量定义
"""

# Pygame 初始化
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 320
TILE_SIZE = 16
SCALE = 2
FPS = 60

# 颜色定义
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (255, 0, 0)
COLOR_GREEN = (0, 255, 0)
COLOR_BLUE = (0, 0, 255)
COLOR_YELLOW = (255, 255, 0)
COLOR_GRAY = (128, 128, 128)
COLOR_DARK_GRAY = (64, 64, 64)
COLOR_LIGHT_GRAY = (192, 192, 192)
COLOR_BG = (30, 30, 30)
COLOR_HP_GREEN = (0, 200, 0)
COLOR_HP_YELLOW = (200, 200, 0)
COLOR_HP_RED = (200, 0, 0)

# 属性颜色
TYPE_COLORS = {
    'FIRE': (255, 100, 50),
    'WATER': (50, 150, 255),
    'GRASS': (50, 200, 50),
    'ELECTRIC': (255, 220, 50),
    'FLYING': (150, 150, 255),
    'FIGHTING': (200, 100, 50),
    'PSYCHIC': (255, 100, 200),
    'DARK': (100, 50, 100),
    'NORMAL': (180, 180, 180),
}

# 游戏状态
class GameState:
    TITLE = 'title'
    WORLD = 'world'
    DIALOG = 'dialog'
    MENU = 'menu'
    BATTLE = 'battle'
    BATTLE_MENU = 'battle_menu'
    SHOP = 'shop'
    PAUSED = 'paused'
    ENDING = 'ending'

# 方向
class Direction:
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"

# 属性枚举
class Type:
    NONE = 0
    NORMAL = 1
    FIRE = 2
    WATER = 3
    GRASS = 4
    ELECTRIC = 5
    FLYING = 6
    FIGHTING = 7
    PSYCHIC = 8
    DARK = 9
    
    @staticmethod
    def to_string(t):
        names = {0: '---', 1: '普通', 2: '火', 3: '水', 4: '草',
                 5: '电', 6: '飞行', 7: '格斗', 8: '超能', 9: '恶'}
        return names.get(t, '???')
    
    @staticmethod
    def to_color(t):
        colors = {
            1: (180, 180, 180), 2: (255, 100, 50), 3: (50, 150, 255),
            4: (50, 200, 50), 5: (255, 220, 50), 6: (150, 150, 255),
            7: (200, 100, 50), 8: (255, 100, 200), 9: (100, 50, 100)
        }
        return colors.get(t, (128, 128, 128))

# 状态异常
class Status:
    NONE = 0
    BURNED = 1
    POISONED = 2
    PARALYZED = 3
    FROZEN = 4
    ASLEEP = 5
    
    @staticmethod
    def to_string(s):
        names = {0: '', 1: '灼伤', 2: '中毒', 3: '麻痹', 4: '冰冻', 5: '睡眠'}
        return names.get(s, '')

# 招式分类
class MoveCategory:
    PHYSICAL = 'physical'
    SPECIAL = 'special'
    STATUS = 'status'

# 属性克制表
TYPE_CHART = {
    #         火   水   草   电   飞   格   超   恶
    2: [1,   0.5, 2,   0.5, 1,   1,   1,   1,   1],  # 火
    3: [2,   2,   0.5, 0.5, 1,   1,   1,   1,   1],   # 水
    4: [0.5, 0.5, 2,   1,   0.5, 1,   1,   1,   1],   # 草
    5: [1,   2,   0.5, 1,   1,   0.5, 1,   1,   1],   # 电
    6: [1,   1,   2,   0.5, 1,   1,   2,   1,   1],   # 飞行
    7: [1,   1,   1,   1,   0.5, 1,   0.5, 1,   2],   # 格斗
    8: [1,   1,   1,   1,   1,   2,   1,   0.5, 0.5], # 超能
    9: [1,   1,   1,   1,   1,   0.5, 2,   1,   0.5],# 恶
}

def get_type_effectiveness(attack_type, defend_types):
    """获取属性克制倍率"""
    if attack_type not in TYPE_CHART:
        return 1.0
    effectiveness = 1.0
    for dt in defend_types:
        if dt == 0:
            continue
        idx = dt if dt < 10 else dt - 1
        if idx < len(TYPE_CHART[attack_type]):
            effectiveness *= TYPE_CHART[attack_type][idx]
    return effectiveness

# 地图ID
MAP_FLOWER_VILLAGE = 'flower_village'
MAP_MORNING_FOREST = 'morning_forest'
MAP_GINKGO_CITY = 'gingko_city'
MAP_STREAM_CITY = 'stream_city'
