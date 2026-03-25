"""
宝可梦数据库 - 包含所有20只宝可梦的数据
"""

from constants import Type, MoveCategory, Status

# 招式数据
MOVES = {
    # ID: (名称, 属性, 分类, 威力, 命中, PP, 效果描述)
    1: ('撞击', Type.NORMAL, MoveCategory.PHYSICAL, 40, 100, 35, '用身体撞击对手'),
    2: ('嚎叫', Type.NORMAL, MoveCategory.STATUS, 0, 100, 40, '大声嚎叫，降低对手攻击'),
    3: ('烟幕', Type.NORMAL, MoveCategory.STATUS, 0, 100, 20, '喷出烟幕，降低对手命中'),
    4: ('藤鞭', Type.GRASS, MoveCategory.PHYSICAL, 45, 100, 25, '像鞭子一样甩出藤蔓'),
    5: ('火花', Type.FIRE, MoveCategory.SPECIAL, 40, 100, 25, '喷出小型火焰'),
    6: ('水枪', Type.WATER, MoveCategory.SPECIAL, 40, 100, 25, '向对手喷水'),
    7: ('电光一闪', Type.ELECTRIC, MoveCategory.PHYSICAL, 40, 100, 35, '高速冲向对手'),
    8: ('燕返', Type.FLYING, MoveCategory.PHYSICAL, 40, 100, 35, '像燕子一样轻盈地攻击'),
    9: ('连续拳', Type.FIGHTING, MoveCategory.PHYSICAL, 40, 100, 35, '快速连打2-5次'),
    10: ('幻象光', Type.PSYCHIC, MoveCategory.STATUS, 0, 100, 30, '发出奇怪光芒，混乱对手'),
    
    # 进阶招式
    21: ('飞叶快刀', Type.GRASS, MoveCategory.PHYSICAL, 55, 95, 25, '飞速射出叶片'),
    22: ('火焰踢', Type.FIRE, MoveCategory.PHYSICAL, 60, 95, 20, '用燃烧的脚踢击'),
    23: ('冲浪', Type.WATER, MoveCategory.SPECIAL, 60, 100, 20, '制造大浪攻击'),
    24: ('雷电', Type.ELECTRIC, MoveCategory.SPECIAL, 60, 100, 20, '用雷电攻击'),
    25: ('翅膀攻击', Type.FLYING, MoveCategory.PHYSICAL, 60, 100, 25, '用翅膀拍击'),
    26: ('爆裂拳', Type.FIGHTING, MoveCategory.PHYSICAL, 60, 100, 20, '能混乱的爆炸拳'),
    27: ('精神强念', Type.PSYCHIC, MoveCategory.SPECIAL, 60, 100, 25, '用精神力量攻击'),
    28: ('咬住', Type.DARK, MoveCategory.PHYSICAL, 60, 100, 25, '用利牙咬住'),
    
    # 高级招式
    41: ('种子炸弹', Type.GRASS, MoveCategory.SPECIAL, 80, 100, 15, '发射种子攻击'),
    42: ('爆炸火焰', Type.FIRE, MoveCategory.SPECIAL, 80, 100, 15, '引发爆炸的火焰'),
    43: ('水炮', Type.WATER, MoveCategory.SPECIAL, 80, 100, 15, '强力水炮'),
    44: ('十万伏特', Type.ELECTRIC, MoveCategory.SPECIAL, 80, 100, 15, '强力电击'),
    45: ('暴风雪', Type.WATER, MoveCategory.SPECIAL, 80, 100, 15, '冰雪暴风'),
    46: ('破坏光线', Type.NORMAL, MoveCategory.SPECIAL, 90, 100, 10, '发射强力光线'),
    47: ('地震', Type.FIGHTING, MoveCategory.PHYSICAL, 100, 100, 10, '引发地震'),
    48: ('精神冲击', Type.PSYCHIC, MoveCategory.SPECIAL, 100, 100, 10, '精神力量攻击'),
}

# 宝可梦种类数据
# 格式: ID: (名称, 属性1, 属性2, HP, 攻击, 防御, 特攻, 特防, 速度, 进化等级, 进化ID, 特性, 升级学习)
POKEMON_SPECIES = {
    # ===== 初级宝可梦 =====
    1: {  # 叶芽兽
        'name': '叶芽兽',
        'type1': Type.GRASS,
        'type2': Type.NONE,
        'base_hp': 55,
        'base_attack': 49,
        'base_defense': 65,
        'base_sp_attack': 49,
        'base_sp_defense': 65,
        'base_speed': 45,
        'evolve_level': 16,
        'evolve_to': 7,
        'ability': '茂盛',
        'level_up_moves': {1: 1, 7: 4, 13: 21},
        'description': '背上种着嫩芽的草苗龟宝可梦，性格害羞但很努力。'
    },
    2: {  # 焰仔兽
        'name': '焰仔兽',
        'type1': Type.FIRE,
        'type2': Type.NONE,
        'base_hp': 45,
        'base_attack': 60,
        'base_defense': 40,
        'base_sp_attack': 70,
        'base_sp_defense': 50,
        'base_speed': 65,
        'evolve_level': 16,
        'evolve_to': 8,
        'ability': '猛火',
        'level_up_moves': {1: 1, 7: 5, 13: 22},
        'description': '像一只毛茸茸的小火猴，尾巴末端燃烧着小小的火焰。'
    },
    3: {  # 水滴兽
        'name': '水滴兽',
        'type1': Type.WATER,
        'type2': Type.NONE,
        'base_hp': 50,
        'base_attack': 45,
        'base_defense': 65,
        'base_sp_attack': 60,
        'base_sp_defense': 55,
        'base_speed': 50,
        'evolve_level': 16,
        'evolve_to': 9,
        'ability': '激流',
        'level_up_moves': {1: 1, 7: 6, 13: 23},
        'description': '头部总是挂着水滴的淡水龟宝可梦，性格温和但内心坚强。'
    },
    4: {  # 闪电鼠
        'name': '闪电鼠',
        'type1': Type.ELECTRIC,
        'type2': Type.NONE,
        'base_hp': 40,
        'base_attack': 45,
        'base_defense': 35,
        'base_sp_attack': 50,
        'base_sp_defense': 40,
        'base_speed': 90,
        'evolve_level': 18,
        'evolve_to': 10,
        'ability': '静电',
        'level_up_moves': {1: 1, 7: 7, 13: 24},
        'description': '毛茸茸的电老鼠，会释放静电，能在黑暗中发光。'
    },
    5: {  # 小雀鸟
        'name': '小雀鸟',
        'type1': Type.FLYING,
        'type2': Type.NONE,
        'base_hp': 40,
        'base_attack': 45,
        'base_defense': 35,
        'base_sp_attack': 40,
        'base_sp_defense': 35,
        'base_speed': 70,
        'evolve_level': 20,
        'evolve_to': 11,
        'ability': '锐利目光',
        'level_up_moves': {1: 1, 7: 8, 13: 25},
        'description': '森林里常见的小鸟宝可梦，喜欢在树梢间跳跃。'
    },
    6: {  # 星光狐
        'name': '星光狐',
        'type1': Type.PSYCHIC,
        'type2': Type.NONE,
        'base_hp': 50,
        'base_attack': 40,
        'base_defense': 45,
        'base_sp_attack': 70,
        'base_sp_defense': 70,
        'base_speed': 60,
        'evolve_level': 22,
        'evolve_to': 12,
        'ability': '同步',
        'level_up_moves': {1: 1, 7: 10, 13: 27},
        'description': '能感应人类情绪的神秘狐狸，额头上的星星会发光。'
    },
    
    # ===== 中级宝可梦 =====
    7: {  # 叶甲兽
        'name': '叶甲兽',
        'type1': Type.GRASS,
        'type2': Type.NONE,
        'base_hp': 60,
        'base_attack': 55,
        'base_defense': 80,
        'base_sp_attack': 60,
        'base_sp_defense': 80,
        'base_speed': 50,
        'evolve_level': 36,
        'evolve_to': 15,
        'ability': '茂盛',
        'level_up_moves': {16: 1, 16: 4, 22: 21, 28: 41},
        'description': '背上长出树叶的龟形宝可梦，壳上开出了小花。'
    },
    8: {  # 烈焰狮
        'name': '烈焰狮',
        'type1': Type.FIRE,
        'type2': Type.NONE,
        'base_hp': 55,
        'base_attack': 75,
        'base_defense': 50,
        'base_sp_attack': 90,
        'base_sp_defense': 60,
        'base_speed': 80,
        'evolve_level': 36,
        'evolve_to': 16,
        'ability': '猛火',
        'level_up_moves': {16: 1, 16: 5, 22: 22, 28: 42},
        'description': '鬃毛燃烧着熊熊烈火的狮子，在黑暗中是最明亮的存在。'
    },
    9: {  # 水甲兽
        'name': '水甲兽',
        'type1': Type.WATER,
        'type2': Type.NONE,
        'base_hp': 60,
        'base_attack': 55,
        'base_defense': 80,
        'base_sp_attack': 75,
        'base_sp_defense': 70,
        'base_speed': 55,
        'evolve_level': 36,
        'evolve_to': 17,
        'ability': '激流',
        'level_up_moves': {16: 1, 16: 6, 22: 23, 28: 43},
        'description': '壳上流水的水龟宝可梦，喜欢在河岸上晒太阳。'
    },
    10: {  # 电飞鼠
        'name': '电飞鼠',
        'type1': Type.ELECTRIC,
        'type2': Type.FLYING,
        'base_hp': 50,
        'base_attack': 55,
        'base_defense': 45,
        'base_sp_attack': 65,
        'base_sp_defense': 50,
        'base_speed': 95,
        'evolve_level': 35,
        'evolve_to': 18,
        'ability': '静电',
        'level_up_moves': {18: 1, 18: 7, 24: 24, 30: 44},
        'description': '能在空中滑翔的电鼠，脸颊能储存电能。'
    },
    11: {  # 风舞鹰
        'name': '风舞鹰',
        'type1': Type.FLYING,
        'type2': Type.NONE,
        'base_hp': 60,
        'base_attack': 65,
        'base_defense': 55,
        'base_sp_attack': 75,
        'base_sp_defense': 55,
        'base_speed': 85,
        'evolve_level': None,  # 需要道具
        'evolve_to': 19,
        'ability': '锐利目光',
        'level_up_moves': {20: 1, 20: 8, 26: 25, 32: 45},
        'description': '舞动翅膀就能创造风的猛禽，姿态优雅有力。'
    },
    12: {  # 灵月狐
        'name': '灵月狐',
        'type1': Type.PSYCHIC,
        'type2': Type.NONE,
        'base_hp': 60,
        'base_attack': 50,
        'base_defense': 55,
        'base_sp_attack': 85,
        'base_sp_defense': 85,
        'base_speed': 70,
        'evolve_level': None,  # 需要道具
        'evolve_to': 20,
        'ability': '同步',
        'level_up_moves': {22: 1, 22: 10, 28: 27, 34: 48},
        'description': '在月光下会发光的狐狸，能读取生物内心的想法。'
    },
    13: {  # 幼拳熊
        'name': '幼拳熊',
        'type1': Type.FIGHTING,
        'type2': Type.NONE,
        'base_hp': 70,
        'base_attack': 80,
        'base_defense': 50,
        'base_sp_attack': 35,
        'base_sp_defense': 50,
        'base_speed': 40,
        'evolve_level': 30,
        'evolve_to': 14,
        'ability': '怪力',
        'level_up_moves': {1: 1, 10: 9, 20: 26, 30: 47},
        'description': '小熊宝宝，喜欢练习拳击，出拳又快又准。'
    },
    14: {  # 小盗鼠
        'name': '小盗鼠',
        'type1': Type.DARK,
        'type2': Type.NONE,
        'base_hp': 40,
        'base_attack': 55,
        'base_defense': 35,
        'base_sp_attack': 40,
        'base_sp_defense': 35,
        'base_speed': 70,
        'evolve_level': 26,
        'evolve_to': 21,
        'ability': '逃跑',
        'level_up_moves': {1: 1, 12: 3, 18: 28, 24: 47},
        'description': '喜欢偷东西的小老鼠，总是在找发光的物品。'
    },
    
    # ===== 高级宝可梦 =====
    15: {  # 叶脊龙
        'name': '叶脊龙',
        'type1': Type.GRASS,
        'type2': Type.NONE,
        'base_hp': 80,
        'base_attack': 85,
        'base_defense': 100,
        'base_sp_attack': 80,
        'base_sp_defense': 100,
        'base_speed': 60,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '茂盛',
        'level_up_moves': {36: 1, 36: 4, 44: 41, 52: 47},
        'description': '背脊长成巨龙形状的植物霸王，是森林的守护者。'
    },
    16: {  # 焰脊虎
        'name': '焰脊虎',
        'type1': Type.FIRE,
        'type2': Type.NONE,
        'base_hp': 75,
        'base_attack': 95,
        'base_defense': 65,
        'base_sp_attack': 110,
        'base_sp_defense': 75,
        'base_speed': 100,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '猛火',
        'level_up_moves': {36: 1, 36: 5, 44: 42, 52: 46},
        'description': '烈焰化作脊鬃的森林之王，传说能召唤太阳之火。'
    },
    17: {  # 水脊鲸
        'name': '水脊鲸',
        'type1': Type.WATER,
        'type2': Type.NONE,
        'base_hp': 85,
        'base_attack': 85,
        'base_defense': 100,
        'base_sp_attack': 95,
        'base_sp_defense': 90,
        'base_speed': 65,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '激流',
        'level_up_moves': {36: 1, 36: 6, 44: 43, 52: 45},
        'description': '巨大的龟形宝可梦，能引发海啸，是海洋的霸主。'
    },
    18: {  # 雷鹰
        'name': '雷鹰',
        'type1': Type.ELECTRIC,
        'type2': Type.FLYING,
        'base_hp': 70,
        'base_attack': 80,
        'base_defense': 65,
        'base_sp_attack': 100,
        'base_sp_defense': 65,
        'base_speed': 110,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '静电',
        'level_up_moves': {35: 1, 35: 7, 42: 44, 50: 46},
        'description': '鸣叫能引发雷雨的雷电之鹰，在暴风雨中最活跃。'
    },
    19: {  # 辉鹰
        'name': '辉鹰',
        'type1': Type.FLYING,
        'type2': Type.NONE,
        'base_hp': 75,
        'base_attack': 80,
        'base_defense': 70,
        'base_sp_attack': 95,
        'base_sp_defense': 70,
        'base_speed': 105,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '天之恩赐',
        'level_up_moves': {35: 1, 35: 8, 42: 25, 50: 45},
        'description': '羽翼闪耀着神圣光芒的光之鹰，传说中的圣鸟。'
    },
    20: {  # 银月狐
        'name': '银月狐',
        'type1': Type.PSYCHIC,
        'type2': Type.NONE,
        'base_hp': 75,
        'base_attack': 65,
        'base_defense': 70,
        'base_sp_attack': 105,
        'base_sp_defense': 100,
        'base_speed': 85,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '同步',
        'level_up_moves': {38: 1, 38: 10, 46: 48, 55: 46},
        'description': '银毛在月下如银河闪耀，能预知未来的狐狸。'
    },
    
    # ===== 野生宝可梦 =====
    21: {  # 阴鼠
        'name': '阴鼠',
        'type1': Type.DARK,
        'type2': Type.NONE,
        'base_hp': 55,
        'base_attack': 75,
        'base_defense': 45,
        'base_sp_attack': 55,
        'base_sp_defense': 45,
        'base_speed': 85,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '逃跑',
        'level_up_moves': {26: 1, 30: 28, 38: 47},
        'description': '洞穴中出没的阴影生物，在黑暗中眼睛会发光。'
    },
    22: {  # 笨雀
        'name': '笨雀',
        'type1': Type.FLYING,
        'type2': Type.NONE,
        'base_hp': 45,
        'base_attack': 50,
        'base_defense': 40,
        'base_sp_attack': 40,
        'base_sp_defense': 40,
        'base_speed': 55,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '锐利目光',
        'level_up_moves': {1: 1, 15: 8},
        'description': '总是撞树的小鸟，方向感不太好但很努力。'
    },
    23: {  # 滴滴鱼
        'name': '滴滴鱼',
        'type1': Type.WATER,
        'type2': Type.NONE,
        'base_hp': 45,
        'base_attack': 40,
        'base_defense': 40,
        'base_sp_attack': 45,
        'base_sp_defense': 40,
        'base_speed': 50,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '悠游自如',
        'level_up_moves': {1: 1, 15: 6},
        'description': '河流里的小鱼宝可梦，总是成群结队地游动。'
    },
    24: {  # 灰炭兽
        'name': '灰炭兽',
        'type1': Type.FIRE,
        'type2': Type.NONE,
        'base_hp': 50,
        'base_attack': 55,
        'base_defense': 55,
        'base_sp_attack': 50,
        'base_sp_defense': 55,
        'base_speed': 35,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '猛火',
        'level_up_moves': {1: 1, 16: 5},
        'description': '躺在沙滩上晒太阳的暖暖宝可梦，冬天是热门宝可梦。'
    },
    25: {  # 缠绕草
        'name': '缠绕草',
        'type1': Type.GRASS,
        'type2': Type.NONE,
        'base_hp': 55,
        'base_attack': 60,
        'base_defense': 50,
        'base_sp_attack': 50,
        'base_sp_defense': 55,
        'base_speed': 40,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '茂盛',
        'level_up_moves': {1: 1, 13: 4, 20: 21},
        'description': '会缠住人的草，虽然有点粘人但其实很温柔。'
    },
    26: {  # 慢慢蛙
        'name': '慢慢蛙',
        'type1': Type.ELECTRIC,
        'type2': Type.NONE,
        'base_hp': 60,
        'base_attack': 50,
        'base_defense': 50,
        'base_sp_attack': 55,
        'base_sp_defense': 55,
        'base_speed': 30,
        'evolve_level': None,
        'evolve_to': None,
        'ability': '静电',
        'level_up_moves': {1: 1, 18: 24},
        'description': '慢慢充电的青蛙，虽然动作慢但能释放强力电击。'
    },
}

def get_pokemon_data(species_id):
    """获取宝可梦数据"""
    return POKEMON_SPECIES.get(species_id)

def get_move_data(move_id):
    """获取招式数据"""
    return MOVES.get(move_id)

def get_species_by_level(species_id, level):
    """检查是否可以进化"""
    data = POKEMON_SPECIES.get(species_id)
    if not data:
        return species_id
    evolve_level = data.get('evolve_level')
    if evolve_level and level >= evolve_level:
        evolve_to = data.get('evolve_to')
        if evolve_to:
            return evolve_to
    return species_id

def learn_moves_for_level(species_id, level):
    """获取指定等级可学习的招式ID列表"""
    data = POKEMON_SPECIES.get(species_id)
    if not data:
        return []
    level_moves = data.get('level_up_moves', {})
    learned = []
    for learn_level, move_id in level_moves.items():
        if learn_level <= level and move_id not in learned:
            learned.append(move_id)
    return learned[-4:]  # 最多4个招式
